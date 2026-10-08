"""Lecture practice and role-scoped faculty API. All durable changes use SQLite."""
import base64, hashlib, io, json, math, os, re, secrets, sqlite3, tempfile, uuid
from pathlib import Path
from datetime import datetime, timezone
from flask import abort, g, jsonify, request, send_file
from faculty_ledger import Ledger

ROLES={'director','lecturer','tutor','materials','assessment-designer','marker','research','citation-reviewer'}
TABLES={
 'lectures':['id','week','title','version','materials','quiz'],
 'lecture_progress':['lecture_id','done','revision','updated'],
 'quiz_attempts':['id','lecture_id','version','answers','result','created'],
 'lecture_feedback':['id','lecture_id','version','clarity','difficulty','comment','created'],
 'faculty':['id','revision','bundle'],
 'proposals':['id','kind','target','author','payload','status','created'],
 'material_versions':['id','lecture_id','title','body','version','created'],
 'decisions':['request_id','actor','payload_hash','result'],
 'assistance':['id','actor','assessment_id','body','created'],
}
DDL='''
CREATE TABLE IF NOT EXISTS lectures(id TEXT PRIMARY KEY,week TEXT NOT NULL,title TEXT NOT NULL,version INTEGER NOT NULL,materials TEXT NOT NULL,quiz TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS lecture_progress(lecture_id TEXT PRIMARY KEY REFERENCES lectures(id),done INTEGER NOT NULL,revision INTEGER NOT NULL,updated TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS quiz_attempts(id TEXT PRIMARY KEY,lecture_id TEXT REFERENCES lectures(id),version INTEGER,answers TEXT,result TEXT,created TEXT);
CREATE TABLE IF NOT EXISTS lecture_feedback(id TEXT PRIMARY KEY,lecture_id TEXT REFERENCES lectures(id),version INTEGER,clarity INTEGER,difficulty INTEGER,comment TEXT,created TEXT);
CREATE TABLE IF NOT EXISTS faculty(id INTEGER PRIMARY KEY CHECK(id=1),revision INTEGER,bundle TEXT);
CREATE TABLE IF NOT EXISTS agent_tokens(id TEXT PRIMARY KEY,name TEXT,role TEXT,digest TEXT UNIQUE,assignments TEXT,revoked INTEGER NOT NULL DEFAULT 0,created TEXT);
CREATE TABLE IF NOT EXISTS proposals(id TEXT PRIMARY KEY,kind TEXT,target TEXT,author TEXT,payload TEXT,status TEXT,created TEXT);
CREATE TABLE IF NOT EXISTS material_versions(id TEXT PRIMARY KEY,lecture_id TEXT REFERENCES lectures(id),title TEXT,body TEXT,version INTEGER,created TEXT);
CREATE TABLE IF NOT EXISTS decisions(request_id TEXT PRIMARY KEY,actor TEXT,payload_hash TEXT,result TEXT);
CREATE TABLE IF NOT EXISTS assistance(id TEXT PRIMARY KEY,actor TEXT,assessment_id TEXT,body TEXT,created TEXT);
'''
def now(): return datetime.now(timezone.utc).isoformat()
def dump(x): return json.dumps(x,ensure_ascii=False,sort_keys=True,allow_nan=False)
def sha(x): return hashlib.sha256(x.encode()).hexdigest()
def uid(): return uuid.uuid4().hex

def migrate(c,root):
    version=c.execute("SELECT value FROM meta WHERE key='schema_version'").fetchone()[0]
    if version not in ('1','2'): raise RuntimeError('Unsupported database version')
    # Callers back up production before deployment; migration is additive and transactional.
    c.execute('BEGIN IMMEDIATE')
    for statement in DDL.split(';'):
        if statement.strip(): c.execute(statement)
    for l in json.loads((root/'seed/lectures.json').read_text()):
        c.execute('INSERT OR IGNORE INTO lectures VALUES(?,?,?,?,?,?)',(l['id'],l['week'],l['title'],1,dump(l['materials']),dump(l['quiz'])))
    c.execute("UPDATE meta SET value='2' WHERE key='schema_version'")

def credential(data,name,role,assignments):
    if role not in ROLES: raise ValueError('Unknown role')
    token=secrets.token_urlsafe(36); ident=uid()
    with sqlite3.connect(Path(data)/'portal.sqlite3') as c:
        c.execute('INSERT INTO agent_tokens VALUES(?,?,?,?,?,0,?)',(ident,name,role,sha(token),dump(assignments),now()))
        c.execute('INSERT INTO audit(action,detail,created) VALUES(?,?,?)',('agent_credential_issued',dump({'id':ident,'name':name,'role':role}),now()))
    return ident,token

def install(app,db,lock,root,data,programme,audit):
    prefix='/api/agent/v1'
    @app.before_request
    def api_guard():
        if request.path=='/health': return
        agent_path=request.path.startswith(prefix+'/')
        if app.config.get('AGENT_API'):
            if not agent_path: abort(404)
        elif agent_path: abort(404)
        if not agent_path:return
        auth=request.headers.get('Authorization','')
        if not auth.startswith('Bearer ') or len(auth)>512:abort(401,description='Agent credential required')
        with db() as c:
            row=c.execute('SELECT * FROM agent_tokens WHERE digest=? AND revoked=0',(sha(auth[7:]),)).fetchone()
        if not row:abort(401,description='Invalid or revoked credential')
        g.agent=dict(row);g.agent['assignments']=json.loads(row['assignments'])

    def role(*allowed):
        if g.agent['role'] not in allowed:abort(403,description='Operation not permitted for this role')
    def assigned(aid):
        if g.agent['role']=='director':return
        if aid not in g.agent['assignments']:abort(403,description='Assessment is not assigned to this credential')
    def body():
        b=request.get_json(silent=True)
        if not isinstance(b,dict):abort(400,description='JSON object required')
        return b
    def text(b,key,limit=50000):
        s=b.get(key)
        if not isinstance(s,str) or not s.strip() or len(s)>limit:abort(400,description='Invalid '+key)
        return s
    def rev(b):
        v=b.get('revision')
        if type(v)!=int or v<0:abort(400,description='Expected revision required')
        return v
    def lecture(c,lid):
        l=c.execute('SELECT * FROM lectures WHERE id=?',(lid,)).fetchone()
        if not l:abort(404)
        return dict(l)
    def faculty(c):
        row=c.execute('SELECT * FROM faculty WHERE id=1').fetchone()
        if not row:abort(409,description='Faculty migration has not been completed')
        return row,json.loads(row['bundle'])
    def public_lecture(l):
        return {**{k:l[k] for k in ['id','week','title','version']},'materials':json.loads(l['materials']),'quiz_available':bool(json.loads(l['quiz']))}
    def learner_state(c):
        return dict(lectures=[public_lecture(dict(r)) for r in c.execute('SELECT * FROM lectures ORDER BY id')],
          lecture_progress=[dict(r) for r in c.execute('SELECT * FROM lecture_progress')],
          quiz_attempts=[{**dict(r),'answers':json.loads(r['answers']),'result':json.loads(r['result'])} for r in c.execute('SELECT * FROM quiz_attempts ORDER BY created')],
          lecture_feedback=[dict(r) for r in c.execute('SELECT * FROM lecture_feedback')],
          published_materials=[dict(r) for r in c.execute('SELECT id,lecture_id,title,version,created FROM material_versions ORDER BY created')])
    app.extensions['learning_state']=learner_state
    @app.get('/api/learning')
    def learning():
        with db() as c:return jsonify(**learner_state(c))
    @app.put('/api/lectures/<lid>/progress')
    def progress(lid):
        b=body();r=rev(b)
        if type(b.get('done'))!=bool:abort(400)
        with lock,db() as c:
            c.execute('BEGIN IMMEDIATE');lecture(c,lid)
            old=c.execute('SELECT revision FROM lecture_progress WHERE lecture_id=?',(lid,)).fetchone()
            if (old[0] if old else 0)!=r:abort(409,description='Lecture changed in another tab. Reload before saving.')
            c.execute('INSERT INTO lecture_progress VALUES(?,?,?,?) ON CONFLICT(lecture_id) DO UPDATE SET done=excluded.done,revision=excluded.revision,updated=excluded.updated',(lid,int(b['done']),r+1,now()))
            audit(c,'lecture_completed',{'lecture_id':lid,'done':b['done'],'revision':r+1})
        return jsonify(revision=r+1)
    @app.get('/api/lectures/<lid>/quiz')
    def quiz(lid):
        with db() as c:l=lecture(c,lid)
        qs=json.loads(l['quiz'])
        if not qs:abort(404,description='Quiz not published yet')
        return jsonify(lecture_id=lid,version=l['version'],questions=[{k:q[k] for k in ['id','prompt','options']} for q in qs])
    @app.post('/api/lectures/<lid>/attempts')
    def attempt(lid):
        b=body();aid=text(b,'request_id',64)
        with lock,db() as c:
            c.execute('BEGIN IMMEDIATE');l=lecture(c,lid);qs=json.loads(l['quiz']);answers=b.get('answers')
            old=c.execute('SELECT * FROM quiz_attempts WHERE id=?',(aid,)).fetchone()
            if old:
                if old['lecture_id']!=lid or old['answers']!=dump(answers) or old['version']!=b.get('version'):abort(409)
                return jsonify(id=aid,result=json.loads(old['result']))
            if b.get('version')!=l['version']:abort(409,description='Lecture changed. Reload the quiz.')
            if not qs or not isinstance(answers,dict) or set(answers)!={q['id'] for q in qs}:abort(400,description='Answer every question')
            if any(type(answers[q['id']])!=int or not 0<=answers[q['id']]<len(q['options']) for q in qs):abort(400)
            result={'score':sum(answers[q['id']]==q['answer'] for q in qs),'total':len(qs),'questions':[{'id':q['id'],'prompt':q['prompt'],'selected':q['options'][answers[q['id']]],'correct':answers[q['id']]==q['answer'],'answer':q['options'][q['answer']],'explanation':q['explanation']} for q in qs]}
            c.execute('INSERT INTO quiz_attempts VALUES(?,?,?,?,?,?)',(aid,lid,l['version'],dump(answers),dump(result),now()));audit(c,'practice_quiz_attempt',{'lecture_id':lid,'attempt':aid})
        return jsonify(id=aid,result=result),201
    @app.post('/api/lectures/<lid>/feedback')
    def feedback(lid):
        b=body();fid=text(b,'request_id',64);comment=b.get('comment','')
        if not isinstance(comment,str) or len(comment)>5000 or any(type(b.get(k))!=int or not 1<=b[k]<=5 for k in ['clarity','difficulty']):abort(400)
        with lock,db() as c:
            c.execute('BEGIN IMMEDIATE');l=lecture(c,lid)
            old=c.execute('SELECT * FROM lecture_feedback WHERE id=?',(fid,)).fetchone()
            values=(fid,lid,b.get('version'),b['clarity'],b['difficulty'],comment)
            if old:
                if tuple(old)[:6]!=values:abort(409)
                return jsonify(id=fid)
            if b.get('version')!=l['version']:abort(409,description='Lecture changed. Reload before sending feedback.')
            c.execute('INSERT INTO lecture_feedback VALUES(?,?,?,?,?,?,?)',(*values,now()));audit(c,'lecture_feedback_saved',{'lecture_id':lid,'feedback_id':fid})
        return jsonify(id=fid),201
    @app.get('/api/published/<mid>')
    def published(mid):
        with db() as c:m=c.execute('SELECT * FROM material_versions WHERE id=?',(mid,)).fetchone()
        if not m:abort(404)
        return send_file(io.BytesIO(m['body'].encode()),as_attachment=True,download_name=mid+'.md',mimetype='text/markdown')
    @app.get('/api/grades')
    def grades():
        with db() as c:
            row=c.execute('SELECT bundle FROM faculty WHERE id=1').fetchone()
            if not row:return jsonify(assessments=[],revision=0)
            bundle=json.loads(row[0]);registry=json.loads(bundle['state/assessments.json'])
            result=[]
            for aid,e in registry['assessments'].items():
                item={'id':aid,'state':e['state'],'attempt':e['attempt'],'reports':[]}
                # Release is per attempt; a later resubmission never hides earlier feedback.
                for a in e['attempts']:
                    if a.get('feedback_released'):
                        item['reports'].append(json.loads(bundle[a['report']]))
                result.append(item)
            return jsonify(assessments=result,revision=registry['revision'])
    @app.get(prefix+'/context')
    def context():
        role('director','lecturer','tutor','materials','assessment-designer','research','citation-reviewer')
        with db() as c:
            row,bundle=faculty(c);reg=json.loads(bundle['state/assessments.json'])
            states={aid:{'state':e['state'],'attempt':e['attempt'],'released':e['released']} for aid,e in reg['assessments'].items()}
            docs={k:v for k,v in bundle.items() if k.startswith(('agents/','protocols/','policies/','skills/','templates/','references/')) or k in ['AGENTS.md','ACADEMIC-POLICY.md','ASSESSMENT-POLICY.md','COURSE-HANDBOOK.md']}
            return jsonify(revision=row['revision'],programme=json.loads(bundle['curriculum/programme.json']),progress=json.loads(bundle['state/progress.json']),assessment_states=states,documents=docs,learning=learner_state(c))
    @app.get(prefix+'/faculty')
    def faculty_read():
        role('director')
        with db() as c:
            row,b=faculty(c)
            return jsonify(revision=row['revision'],bundle=b,proposals=[dict(r) for r in c.execute('SELECT * FROM proposals ORDER BY created')],submissions=[dict(r) for r in c.execute('SELECT * FROM submissions')],assistance=[dict(r) for r in c.execute('SELECT * FROM assistance ORDER BY created')])
    @app.get(prefix+'/assessments/<aid>/packet')
    def packet(aid):
        role('director','marker','citation-reviewer');assigned(aid)
        with db() as c:
            row,bundle=faculty(c);registry=json.loads(bundle['state/assessments.json']);e=registry['assessments'].get(aid)
            if not e or e['state'] not in ['SUBMITTED','MARKED','FEEDBACK','CLOSED']:abort(409,description='No frozen submission available')
            if g.agent['role']=='marker' and e['state']!='SUBMITTED':abort(409,description='Marking assignment is not awaiting a report')
            with tempfile.TemporaryDirectory() as tmp:
                unpack(bundle,Path(tmp));Ledger(tmp).verify(e)
            a=e['attempts'][-1];sid=a.get('portal_submission_id')
            files=[dict(r) for r in c.execute('SELECT * FROM files WHERE submission_id=?',(sid,))]
            submission=c.execute('SELECT assistance FROM submissions WHERE id=?',(sid,)).fetchone()
            week=next((w for w in programme['weeks'] if w['weekly_assessment_id']==aid),None)
            return jsonify(assessment_id=aid,attempt=e['attempt'],revision=row['revision'],instructions={k:bundle[k] for k in ['agents/marker-examiner.md','ACADEMIC-POLICY.md','ASSESSMENT-POLICY.md','protocols/HANDOFF.md','skills/mark-submission/SKILL.md'] if k in bundle},contract={k:bundle[k] for k in e['contract']},contract_hashes=e['contract'],submission_manifest=a['manifest'],files=files,outcomes=week['learning_outcomes'] if week else e.get('outcomes',[]),assistance=submission[0] if submission else '',execution_limits='Do not execute uploads automatically. Use only this frozen packet; exclude teaching history and previous grades.')
    @app.get(prefix+'/assessments/<aid>/files/<fid>')
    def agent_file(aid,fid):
        role('director','marker','citation-reviewer');assigned(aid)
        with db() as c:
            _,bundle=faculty(c);e=json.loads(bundle['state/assessments.json'])['assessments'].get(aid)
            if not e or not e['attempts']:abort(404)
            r=c.execute('SELECT * FROM files WHERE id=? AND submission_id=?',(fid,e['attempts'][-1].get('portal_submission_id'))).fetchone()
            if not r:abort(404)
        p=data/'uploads'/fid
        if hashlib.sha256(p.read_bytes()).hexdigest()!=r['sha256']:abort(409,description='Submission checksum mismatch')
        return send_file(p,as_attachment=True,download_name=r['name'],mimetype='application/octet-stream')
    @app.post(prefix+'/proposals')
    def propose():
        b=body();kind=b.get('kind');target=text(b,'target',128);payload=b.get('payload')
        allowed={'material':('director','lecturer','materials'),'quiz':('director','lecturer','assessment-designer'),'lecture':('director','lecturer','materials'),'assessment':('director','assessment-designer'),'mark':('marker',),'progress':('director','tutor','lecturer','research')}
        if kind not in allowed:abort(400)
        role(*allowed[kind])
        if not isinstance(payload,dict) or len(dump(payload))>500000:abort(400)
        with lock,db() as c:
            c.execute('BEGIN IMMEDIATE')
            if kind=='mark':
                assigned(target);_,bundle=faculty(c)
                e=json.loads(bundle['state/assessments.json'])['assessments'].get(target)
                if not e or e['state']!='SUBMITTED':abort(409)
                if payload.get('attempt')!=e['attempt']:abort(409,description='Wrong attempt')
            ident=uid();c.execute('INSERT INTO proposals VALUES(?,?,?,?,?,?,?)',(ident,kind,target,g.agent['id'],dump(payload),'PENDING',now()));audit(c,'agent_proposal',{'actor':g.agent['id'],'role':g.agent['role'],'proposal':ident,'kind':kind})
        return jsonify(id=ident),201
    @app.get(prefix+'/proposals')
    def proposal_list():
        with db() as c:
            rows=c.execute('SELECT * FROM proposals ORDER BY created') if g.agent['role']=='director' else c.execute('SELECT * FROM proposals WHERE author=? ORDER BY created',(g.agent['id'],))
            return jsonify(proposals=[dict(r) for r in rows])
    @app.post(prefix+'/assistance')
    def assistance():
        role('director','tutor','lecturer','research','materials','assessment-designer')
        b=body();aid=text(b,'assessment_id',128);entry=text(b,'body',5000)
        with db() as c:
            ident=uid();c.execute('INSERT INTO assistance VALUES(?,?,?,?,?)',(ident,g.agent['id'],aid,entry,now()));audit(c,'assistance_recorded',{'actor':g.agent['id'],'assessment_id':aid,'id':ident})
        return jsonify(id=ident),201
    @app.post(prefix+'/decisions')
    def decision():
        role('director');b=body();expected=rev(b);rid=text(b,'request_id',128);reason=text(b,'reason',5000)
        action=b.get('action');aid=b.get('assessment_id');digest=sha(dump(b))
        try:
            with lock,db() as c:
                c.execute('BEGIN IMMEDIATE')
                old=c.execute('SELECT * FROM decisions WHERE request_id=?',(rid,)).fetchone()
                if old:
                    if old['actor']!=g.agent['id'] or old['payload_hash']!=digest:abort(409,description='Request ID already used')
                    return jsonify(**json.loads(old['result']))
                row,bundle=faculty(c)
                if row['revision']!=expected:abort(409,description='Stale faculty revision; reload and reconcile')
                old_hash=sha(row['bundle'])
                with tempfile.TemporaryDirectory() as tmp:
                    folder=Path(tmp);unpack(bundle,folder);ledger=Ledger(folder);lr=ledger.data['revision']
                    if action=='accept-proposal':
                        proposal=c.execute('SELECT * FROM proposals WHERE id=?',(b.get('proposal_id'),)).fetchone()
                        if not proposal or proposal['status']!='PENDING':abort(409,description='Proposal is not pending')
                        p=json.loads(proposal['payload']);target=proposal['target'];kind=proposal['kind']
                        if kind=='assessment':
                            if not re.fullmatch('[A-Za-z0-9_-]+',target):abort(400)
                            ledger.create(target,lr)
                            contract=folder/'drafts'/target;contract.mkdir(parents=True)
                            for key,name in [('brief','brief.md'),('rubric','rubric.json'),('scheme','scheme.md')]:
                                value=p.get(key)
                                if not value:abort(400,description='Brief, rubric and scheme required')
                                (contract/name).write_text(dump(value) if key=='rubric' else value)
                            ledger.entry(target)['outcomes']=p.get('outcomes',[])
                            (folder/'state/assessments.json').write_text(dump(ledger.data))
                        elif kind=='mark':
                            report=folder/'incoming.json';report.write_text(dump(p));ledger.mark(target,lr,report);report.unlink()
                        elif kind=='progress':
                            pr=json.loads((folder/'state/progress.json').read_text());w=pr['weeks'].get(target)
                            if not w or p.get('status') not in ['NOT_STARTED','IN_PROGRESS','SUBMITTED','COMPLETE']:abort(400)
                            evidence=p.get('evidence')
                            if not isinstance(evidence,list) or not evidence:abort(400,description='Evidence required')
                            if p['status']=='COMPLETE':
                                week=next(w for w in programme['weeks'] if w['id']==target);e=ledger.data['assessments'].get(week['weekly_assessment_id'])
                                if not e or e['state'] not in ['FEEDBACK','CLOSED'] or e['attempts'][-1].get('recorded_score',0)<40:abort(409,description='A released passing portfolio is required')
                                if set(p.get('outcome_ids',[]))!={o['id'] for o in week['learning_outcomes']}:abort(400,description='Evidence for both outcomes required')
                            w.update(status=p['status'],evidence=evidence,gaps=p.get('gaps',[]));pr['revision']+=1;(folder/'state/progress.json').write_text(dump(pr))
                        elif kind=='lecture':
                            if not re.fullmatch('[A-Za-z0-9_-]+',target) or p.get('week') not in {w['id'] for w in programme['weeks']}:abort(400)
                            title=text(p,'title',200);mids=p.get('materials',[])
                            available=json.loads((root/'seed/materials.json').read_text())
                            if not isinstance(mids,list) or (not mids and not p.get('body')) or any(not any(m['id']==mid and m['week']==p['week'] for m in available) for mid in mids):abort(400,description='Lecture requires material IDs from its week or a Markdown body')
                            c.execute('INSERT INTO lectures VALUES(?,?,?,?,?,?)',(target,p['week'],title,1,dump(mids),'[]'))
                            if p.get('body'):c.execute('INSERT INTO material_versions VALUES(?,?,?,?,?,?)',(uid(),target,title,text(p,'body',400000),1,now()))
                        elif kind=='material':
                            l=lecture(c,target)
                            if p.get('version')!=l['version']:abort(409,description='Material proposal targets an older lecture version')
                            title=text(p,'title',200);content=text(p,'body',400000)
                            c.execute('INSERT INTO material_versions VALUES(?,?,?,?,?,?)',(uid(),target,title,content,l['version']+1,now()))
                            c.execute('UPDATE lectures SET version=version+1,quiz=? WHERE id=?',('[]',target))
                        elif kind=='quiz':
                            l=lecture(c,target)
                            if p.get('version')!=l['version']:abort(409,description='Quiz proposal targets an older lecture version')
                            validate_quiz(p.get('questions'));c.execute('UPDATE lectures SET quiz=?,version=version+1 WHERE id=?',(dump(p['questions']),target))
                        c.execute("UPDATE proposals SET status='ACCEPTED' WHERE id=?",(proposal['id'],))
                    elif action=='reject-proposal':
                        result=c.execute("UPDATE proposals SET status='REJECTED' WHERE id=? AND status='PENDING'",(b.get('proposal_id'),))
                        if result.rowcount!=1:abort(409)
                    elif action=='activate':
                        e=ledger.entry(aid)
                        if e['state']=='DRAFT':
                            d=folder/'drafts'/aid;ledger.activate(aid,lr,d/'brief.md',d/'rubric.json',d/'scheme.md')
                        else:ledger.activate(aid,lr)
                    elif action=='link-submission':
                        sid=text(b,'submission_id',64);sub=c.execute('SELECT * FROM submissions WHERE id=?',(sid,)).fetchone()
                        if not sub:abort(404)
                        expected_topic=next((w['id'] for w in programme['weeks'] if w['weekly_assessment_id']==aid),aid)
                        if sub['topic']!=expected_topic:abort(400,description='Submission belongs to another assessment topic')
                        e=ledger.entry(aid)
                        if any(a.get('portal_submission_id')==sid for a in e['attempts']):abort(409,description='Submission already linked')
                        incoming=folder/'incoming';incoming.mkdir();names=set()
                        for f in c.execute('SELECT * FROM files WHERE submission_id=?',(sid,)):
                            if f['name'] in names or Path(f['name']).name!=f['name']:abort(400,description='Duplicate or unsafe submission filenames')
                            names.add(f['name']);raw=(data/'uploads'/f['id']).read_bytes()
                            if hashlib.sha256(raw).hexdigest()!=f['sha256']:abort(409,description='Submission checksum mismatch')
                            (incoming/f['name']).write_bytes(raw)
                        if not any(p.suffix in ['.txt','.md','.py','.csv','.json'] for p in incoming.iterdir()):abort(400,description='Include a UTF-8 text rendition for evidence-based marking')
                        ledger.submit(aid,lr,incoming);ledger.entry(aid)['attempts'][-1]['portal_submission_id']=sid
                        (folder/'state/assessments.json').write_text(dump(ledger.data))
                        import shutil;shutil.rmtree(incoming)
                    elif action in ['feedback','resubmit','close']:
                        ledger.transition(aid,lr,{'feedback':'FEEDBACK','resubmit':'RESUBMISSION','close':'CLOSED'}[action])
                        if action=='feedback':
                            ledger.entry(aid)['attempts'][-1]['feedback_released']=True;(folder/'state/assessments.json').write_text(dump(ledger.data))
                    elif action=='release-solutions':ledger.release(aid,lr)
                    else:abort(400,description='Unknown decision action')
                    # Binary frozen submissions are retained losslessly in the private bundle.
                    updated=pack(folder)
                event={'actor':g.agent['id'],'role':'director','action':action,'reason':reason,'revision':expected+1,'request_id':rid,'old_bundle_sha256':old_hash,'new_bundle_sha256':sha(dump(updated)),'proposal_id':b.get('proposal_id'),'assessment_id':aid,'submission_id':b.get('submission_id'),'changes':{key:{'before':bundle.get(key),'after':updated.get(key)} for key in set(bundle)|set(updated) if bundle.get(key)!=updated.get(key) and key in ['state/progress.json','state/assessments.json']}}
                c.execute('UPDATE faculty SET revision=?,bundle=? WHERE id=1',(expected+1,dump(updated)));audit(c,'faculty_decision',event)
                result={'ok':True,'revision':expected+1};c.execute('INSERT INTO decisions VALUES(?,?,?,?)',(rid,g.agent['id'],digest,dump(result)))
            return jsonify(**result)
        except (ValueError,KeyError,TypeError,OSError,sqlite3.IntegrityError) as ex:abort(400,description='Invalid decision: '+str(ex))


def validate_quiz(qs):
    if not isinstance(qs,list) or len(qs)!=5:raise ValueError('A practice quiz needs five questions')
    if len({q['id'] for q in qs})!=5:raise ValueError('Question IDs must be unique')
    for q in qs:
        if not all(isinstance(q.get(k),str) and q[k].strip() for k in ['id','prompt','explanation']):raise ValueError('Incomplete question')
        if not isinstance(q.get('options'),list) or not 2<=len(q['options'])<=6 or not all(isinstance(x,str) and x.strip() for x in q['options']):raise ValueError('Invalid choices')
        if type(q.get('answer'))!=int or not 0<=q['answer']<len(q['options']):raise ValueError('Invalid answer')

def unpack(bundle,folder):
    for name,value in bundle.items():
        p=Path(name)
        if p.is_absolute() or '..' in p.parts:raise ValueError('Unsafe faculty path')
        dest=folder/p;dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_bytes(base64.b64decode(value['base64'],validate=True) if isinstance(value,dict) else value.encode())

def pack(folder):
    result={}
    for p in folder.rglob('*'):
        if p.is_file():
            try:value=p.read_text()
            except UnicodeDecodeError:value={'base64':base64.b64encode(p.read_bytes()).decode()}
            result[str(p.relative_to(folder))]=value
    return result
