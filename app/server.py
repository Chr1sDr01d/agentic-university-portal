"""Single-learner course portal. Personal study records never mutate faculty ledgers."""
from pathlib import Path
from datetime import datetime, timezone, timedelta
from contextlib import contextmanager
import hashlib, hmac, json, os, secrets, sqlite3, threading, time, uuid, zipfile, tempfile
from flask import Flask, request, session, jsonify, send_file, render_template, abort
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename

ROOT=Path(__file__).resolve().parent
TASKS={'lecture':'Lecture studied','reading':'Reading / maths completed','worksheet':'Worksheet attempted','lab':'Lab completed','quiz':'Quiz attempted','reflection':'Reflection written'}

def create_app(data_dir=None):
    app=Flask(__name__)
    app.json.sort_keys=False
    app.config['AGENT_API']=os.environ.get('PORTAL_AGENT_API')=='true'
    data=Path(data_dir or os.environ.get('PORTAL_DATA','/data'));data.mkdir(parents=True,exist_ok=True)
    uploads=data/'uploads';uploads.mkdir(exist_ok=True)
    lock=threading.RLock();dbpath=data/'portal.sqlite3'
    def private_file(path,value):
        try:
            with os.fdopen(os.open(path,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600),'w') as f:f.write(value)
        except FileExistsError:pass
        return path.read_text().strip()
    key=private_file(data/'session.key',secrets.token_hex(32))
    setup_code=private_file(data/'setup.code',secrets.token_urlsafe(24))
    app.config.update(SECRET_KEY=key,MAX_CONTENT_LENGTH=32*1024*1024,SESSION_COOKIE_HTTPONLY=True,SESSION_COOKIE_SAMESITE='Lax',SESSION_COOKIE_SECURE=os.environ.get('COOKIE_SECURE','false').lower()=='true',PERMANENT_SESSION_LIFETIME=timedelta(hours=12),DATA_DIR=str(data))
    @contextmanager
    def db():
        c=sqlite3.connect(dbpath,timeout=20);c.row_factory=sqlite3.Row;c.execute('PRAGMA foreign_keys=ON')
        try:yield c;c.commit()
        except Exception:c.rollback();raise
        finally:c.close()
    with db() as c:
        c.execute('PRAGMA journal_mode=WAL')
        c.executescript('''CREATE TABLE IF NOT EXISTS meta(key TEXT PRIMARY KEY,value TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS checks(topic TEXT,task TEXT,done INTEGER NOT NULL,revision INTEGER NOT NULL,updated TEXT NOT NULL,PRIMARY KEY(topic,task));
        CREATE TABLE IF NOT EXISTS notes(topic TEXT PRIMARY KEY,body TEXT NOT NULL,revision INTEGER NOT NULL,updated TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS note_history(id INTEGER PRIMARY KEY,topic TEXT,body TEXT,revision INTEGER,created TEXT);
        CREATE TABLE IF NOT EXISTS submissions(id TEXT PRIMARY KEY,topic TEXT,attempt INTEGER,assistance TEXT,created TEXT,UNIQUE(topic,attempt));
        CREATE TABLE IF NOT EXISTS files(id TEXT PRIMARY KEY,submission_id TEXT NOT NULL REFERENCES submissions(id),name TEXT,sha256 TEXT,size INTEGER);
        CREATE TABLE IF NOT EXISTS audit(id INTEGER PRIMARY KEY,action TEXT,detail TEXT,created TEXT);
        CREATE TABLE IF NOT EXISTS attempts(ip TEXT,at REAL);
        INSERT OR IGNORE INTO meta VALUES('schema_version','1');''')
        from learning import migrate
        migrate(c,ROOT)
    load=lambda name:json.loads((ROOT/'seed'/name).read_text())
    programme=load('programme.json');schedule=load('schedule.json');resources=load('resources.json');materials=load('materials.json')
    weeks={w['id']:w for w in programme['weeks']};resourceids={r['id'] for r in resources}
    topics=set(weeks)|{'course','RP'}|{f'RP-W{n:02}' for n in range(1,17)}|{f'S{s}-{t}' for s in range(1,5) for t in ['PROJECT','EXAM','DEFENCE']}
    def now():return datetime.now(timezone.utc).isoformat()
    def audit(c,action,detail):c.execute('INSERT INTO audit(action,detail,created) VALUES(?,?,?)',(action,json.dumps(detail),now()))
    def meta(c,k):
        r=c.execute('SELECT value FROM meta WHERE key=?',(k,)).fetchone();return r[0] if r else None
    def owner():
        with db() as c:return meta(c,'password_hash')
    def authenticated():
        if not session.get('auth'):return False
        with db() as c:return hmac.compare_digest(session.get('generation',''),meta(c,'generation') or 'none')
    def token():
        if 'csrf' not in session:session['csrf']=secrets.token_urlsafe(32)
        return session['csrf']
    def rate_limit():
        ip=request.remote_addr or 'unknown'
        with db() as c:
            c.execute('DELETE FROM attempts WHERE at<?',(time.time()-900,))
            count=c.execute('SELECT count(*) FROM attempts WHERE ip=?',(ip,)).fetchone()[0]
            if count>=10:abort(429,description='Too many sign-in attempts. Try again in 15 minutes.')
            c.execute('INSERT INTO attempts VALUES(?,?)',(ip,time.time()))
    @app.before_request
    def guard():
        if request.path=='/health':return
        if app.config['AGENT_API'] or request.path.startswith('/api/agent/v1/'):return
        if request.method not in ['GET','HEAD','OPTIONS']:
            origin=request.headers.get('Origin')
            if origin and origin!=request.host_url.rstrip('/'):abort(403,description='Request origin does not match this portal.')
            supplied=request.headers.get('X-CSRF-Token','')
            if not supplied or not hmac.compare_digest(supplied,session.get('csrf','')):abort(403,description='Please reload the page before saving.')
        public=request.path in ['/','/api/session','/api/login','/api/setup'] or request.path.startswith('/static/')
        if not public and not authenticated():abort(401,description='Please sign in.')
    @app.after_request
    def headers(response):
        response.headers['X-Content-Type-Options']='nosniff';response.headers['Referrer-Policy']='same-origin'
        response.headers['Cache-Control']='no-store'
        response.headers.setdefault('Content-Security-Policy',"default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; object-src 'none'; base-uri 'none'; frame-ancestors 'none'; form-action 'self'")
        return response
    @app.errorhandler(400)
    @app.errorhandler(401)
    @app.errorhandler(403)
    @app.errorhandler(404)
    @app.errorhandler(409)
    @app.errorhandler(413)
    @app.errorhandler(429)
    def error(e):return jsonify(error=e.description),e.code
    @app.get('/health')
    def health():
        with db() as c:c.execute('SELECT 1').fetchone()
        return jsonify(status='ok')
    @app.get('/')
    def index():return render_template('index.html')
    @app.get('/api/session')
    def session_info():return jsonify(authenticated=authenticated(),setup_required=not bool(owner()),csrf=token())
    def signin(c):
        session.clear();session['auth']=True;session['generation']=meta(c,'generation');session.permanent=True;return jsonify(ok=True,csrf=token())
    @app.post('/api/setup')
    def setup():
        rate_limit();body=request.get_json(silent=True) or {};pw=body.get('password','');code=body.get('code','')
        if not isinstance(pw,str) or not 12<=len(pw)<=256:abort(400,description='Choose a password with 12–256 characters.')
        if not isinstance(code,str) or not hmac.compare_digest(code,setup_code):abort(403,description='Setup code is incorrect.')
        with lock,db() as c:
            if meta(c,'password_hash'):abort(409,description='This portal already has an owner. Sign in instead.')
            c.execute('INSERT INTO meta VALUES(?,?)',('password_hash',generate_password_hash(pw)))
            c.execute('INSERT INTO meta VALUES(?,?)',('generation',secrets.token_hex(24)))
            audit(c,'owner_created',{});return signin(c)
    @app.post('/api/login')
    def login():
        rate_limit();pw=(request.get_json(silent=True) or {}).get('password','')
        with lock,db() as c:
            saved=meta(c,'password_hash')
            if not isinstance(pw,str) or len(pw)>256 or not saved or not check_password_hash(saved,pw):abort(401,description='Password not recognised.')
            c.execute('DELETE FROM attempts WHERE ip=?',(request.remote_addr or 'unknown',));return signin(c)
    @app.post('/api/logout')
    def logout():session.clear();return jsonify(ok=True)
    @app.post('/api/password')
    def password():
        b=request.get_json(silent=True) or {};old=b.get('current','');new=b.get('password','')
        if not isinstance(new,str) or not 12<=len(new)<=256:abort(400,description='Use 12–256 characters.')
        with lock,db() as c:
            if not isinstance(old,str) or not check_password_hash(meta(c,'password_hash'),old):abort(403,description='Current password is incorrect.')
            c.execute("UPDATE meta SET value=? WHERE key='password_hash'",(generate_password_hash(new),));c.execute("UPDATE meta SET value=? WHERE key='generation'",(secrets.token_hex(24),));audit(c,'password_changed',{});return signin(c)
    def state():
        with db() as c:
            return dict(checks=[dict(r) for r in c.execute('SELECT * FROM checks')],notes=[dict(r) for r in c.execute('SELECT * FROM notes')],submissions=[dict(r) for r in c.execute('SELECT * FROM submissions ORDER BY created DESC')],files=[dict(r) for r in c.execute('SELECT * FROM files')],activity=[dict(r) for r in c.execute("SELECT * FROM audit WHERE action NOT IN ('faculty_decision','agent_proposal','agent_credential_issued','agent_credential_revoked','faculty_authority_imported','assistance_recorded') ORDER BY id DESC LIMIT 40")])
    @app.get('/api/state')
    def get_state():return jsonify(**state(),programme=programme,schedule=schedule,resources=resources,materials=materials,tasks=TASKS,topics=sorted(topics),server_time=now())
    def revision(b):
        r=b.get('revision');
        if type(r)!=int or r<0:abort(400,description='A valid revision is required.')
        return r
    @app.put('/api/check')
    def check():
        b=request.get_json(silent=True) or {};topic=b.get('topic');task=b.get('task');rev=revision(b)
        if not isinstance(topic,str) or not isinstance(task,str):abort(400)
        valid=(topic in topics and task in TASKS) or (topic=='resources' and task in resourceids)
        if not valid or type(b.get('done'))!=bool:abort(400,description='Unknown checklist item.')
        with lock,db() as c:
            previous=c.execute('SELECT revision FROM checks WHERE topic=? AND task=?',(topic,task)).fetchone()
            if (previous[0] if previous else 0)!=rev:abort(409,description='This item changed in another tab. Reload to see the latest version.')
            c.execute('INSERT INTO checks VALUES(?,?,?,?,?) ON CONFLICT(topic,task) DO UPDATE SET done=excluded.done,revision=excluded.revision,updated=excluded.updated',(topic,task,int(b['done']),rev+1,now()));audit(c,'check_changed',{'topic':topic,'task':task,'done':b['done']})
        return jsonify(ok=True,revision=rev+1)
    @app.put('/api/notes')
    def notes():
        b=request.get_json(silent=True) or {};topic=b.get('topic');body=b.get('body');rev=revision(b)
        if not isinstance(topic,str) or topic not in topics or not isinstance(body,str) or len(body)>50000:abort(400,description='Choose a valid topic and keep notes below 50,000 characters.')
        with lock,db() as c:
            old=c.execute('SELECT body,revision FROM notes WHERE topic=?',(topic,)).fetchone()
            if (old['revision'] if old else 0)!=rev:abort(409,description='Notes changed in another tab. Copy your text before reloading; the saved version was not overwritten.')
            if old:c.execute('INSERT INTO note_history(topic,body,revision,created) VALUES(?,?,?,?)',(topic,old['body'],old['revision'],now()))
            c.execute('INSERT INTO notes VALUES(?,?,?,?) ON CONFLICT(topic) DO UPDATE SET body=excluded.body,revision=excluded.revision,updated=excluded.updated',(topic,body,rev+1,now()));audit(c,'notes_saved',{'topic':topic,'revision':rev+1})
        return jsonify(ok=True,revision=rev+1)
    @app.get('/api/notes/<topic>/history')
    def note_history(topic):
        if topic not in topics:abort(404)
        with db() as c:return jsonify(history=[dict(r) for r in c.execute('SELECT * FROM note_history WHERE topic=? ORDER BY revision DESC',(topic,))])
    @app.post('/api/submissions')
    def submit():
        topic=request.form.get('topic','');assistance=request.form.get('assistance','').strip();files=request.files.getlist('files')
        if topic not in topics or topic=='course' or not 1<=len(assistance)<=5000 or not 1<=len(files)<=10:abort(400,description='Choose an assessment, add an assistance declaration and upload 1–10 files (32 MB total request limit).')
        sid=uuid.uuid4().hex;written=[]
        try:
            with lock,db() as c:
                attempt=c.execute('SELECT COALESCE(MAX(attempt),0)+1 FROM submissions WHERE topic=?',(topic,)).fetchone()[0]
                c.execute('INSERT INTO submissions VALUES(?,?,?,?,?)',(sid,topic,attempt,assistance,now()))
                for f in files:
                    name=secure_filename(f.filename or '')
                    if not name:abort(400,description='A file needs a valid name.')
                    fid=uuid.uuid4().hex;path=uploads/fid;sha=hashlib.sha256();size=0
                    with path.open('xb') as dest:
                        written.append(path)
                        while chunk:=f.stream.read(1024*1024):
                            size+=len(chunk);sha.update(chunk);dest.write(chunk)
                        dest.flush();os.fsync(dest.fileno())
                    c.execute('INSERT INTO files VALUES(?,?,?,?,?)',(fid,sid,name,sha.hexdigest(),size))
                audit(c,'submission_saved',{'topic':topic,'attempt':attempt,'submission_id':sid})
            return jsonify(ok=True,id=sid,attempt=attempt),201
        except Exception:
            for path in written:path.unlink(missing_ok=True)
            raise
    @app.get('/api/files/<fid>')
    def download(fid):
        with db() as c:r=c.execute('SELECT * FROM files WHERE id=?',(fid,)).fetchone()
        if not r:abort(404)
        return send_file(uploads/r['id'],as_attachment=True,download_name=r['name'],mimetype='application/octet-stream')
    @app.get('/api/materials/<mid>')
    def material(mid):
        r=next((m for m in materials if m['id']==mid),None)
        if not r:abort(404)
        path=ROOT/'materials'/r['filename'];inline=path.suffix=='.html'
        response=send_file(path,as_attachment=not inline,download_name=r['filename'])
        if inline:response.headers['Content-Security-Policy']="sandbox allow-scripts; default-src 'none'; img-src data:; style-src 'unsafe-inline'; script-src 'unsafe-inline'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'"
        return response
    @app.get('/api/export')
    def export():
        with db() as c:learning=app.extensions['learning_state'](c)
        return jsonify(exported=now(),format='study-record-v2',**state(),**learning)
    @app.get('/api/backup')
    def backup():
        # Single Gunicorn worker + lock gives one consistent DB/file snapshot.
        with lock:
            temp=tempfile.TemporaryDirectory();directory=Path(temp.name);snapshot=directory/'portal.sqlite3'
            with db() as c:
                dst=sqlite3.connect(snapshot);c.backup(dst);dst.close()
                committed_files=[uploads/r[0] for r in c.execute('SELECT id FROM files')]
            archive=directory/'portal-backup.zip'
            manifest={'format':'portal-backup-v1','created':now(),'files':{}}
            with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
                for path,arc in [(snapshot,'portal.sqlite3')]+[(f,'uploads/'+f.name) for f in sorted(committed_files)]:
                    z.write(path,arc);manifest['files'][arc]=hashlib.sha256(path.read_bytes()).hexdigest()
                z.writestr('manifest.json',json.dumps(manifest,indent=2))
            response=send_file(archive,as_attachment=True,download_name='university-backup-'+datetime.now(timezone.utc).strftime('%Y%m%d-%H%M%S')+'.zip')
            response.call_on_close(temp.cleanup);return response
    from learning import install
    install(app,db,lock,ROOT,data,programme,audit)
    app.extensions['portal_db']=db;app.extensions['portal_lock']=lock
    return app
