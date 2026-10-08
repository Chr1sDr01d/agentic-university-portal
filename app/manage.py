"""Offline owner administration and restore to an EMPTY data directory."""
from pathlib import Path
import argparse,hashlib,json,os,re,sqlite3,zipfile,getpass,secrets
from werkzeug.security import generate_password_hash

def restore(archive,target):
    target=Path(target)
    if target.exists() and any(target.iterdir()):raise ValueError('Restore requires an empty target directory. Keep the old volume as a recovery copy.')
    with zipfile.ZipFile(archive) as z:
        names=z.namelist()
        if len(set(names))!=len(names) or len(names)>10000 or sum(i.file_size for i in z.infolist())>5*1024**3:raise ValueError('Invalid or oversized backup.')
        if any(not (n in ['portal.sqlite3','manifest.json'] or re.fullmatch(r'uploads/[a-f0-9]{32}',n)) for n in names):raise ValueError('Unexpected backup path.')
        manifest=json.loads(z.read('manifest.json'))
        if manifest.get('format')!='portal-backup-v1' or set(manifest.get('files',{}))!=set(names)-{'manifest.json'}:raise ValueError('Invalid backup manifest.')
        for n,sha in manifest['files'].items():
            if hashlib.sha256(z.read(n)).hexdigest()!=sha:raise ValueError('Backup checksum failed: '+n)
        target.mkdir(parents=True,exist_ok=True)
        for n in names:
            if n=='manifest.json':continue
            dest=target/n;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(z.read(n))
    with sqlite3.connect(target/'portal.sqlite3') as c:
        if c.execute('PRAGMA integrity_check').fetchone()[0]!='ok':raise ValueError('Database integrity failed.')
        c.execute('DELETE FROM attempts')
        if c.execute("SELECT 1 FROM sqlite_master WHERE name='agent_tokens'").fetchone():c.execute('UPDATE agent_tokens SET revoked=1')
    print('Restored database and uploads. Start the portal and sign in with your existing password.')

def agent_admin():
    import sys
    from learning import credential, ROLES, dump, now
    p=argparse.ArgumentParser()
    p.add_argument('command',choices=['issue-agent','revoke-agent','list-agents','import-faculty'])
    p.add_argument('--name');p.add_argument('--role',choices=sorted(ROLES));p.add_argument('--assessment',action='append',default=[]);p.add_argument('--id');p.add_argument('--source')
    a=p.parse_args();data=Path(os.environ.get('PORTAL_DATA','/data'))
    if a.command=='issue-agent':
        if not a.name or not a.role:p.error('--name and --role required')
        if a.role in ['marker','citation-reviewer'] and not a.assessment:p.error('Assign at least one --assessment')
        ident,token=credential(data,a.name,a.role,a.assessment)
        print(json.dumps({'id':ident,'token':token,'role':a.role}));return
    with sqlite3.connect(data/'portal.sqlite3') as c:
        if a.command=='list-agents':
            print(json.dumps(c.execute('SELECT id,name,role,assignments,revoked FROM agent_tokens').fetchall()));return
        if a.command=='revoke-agent':
            if not a.id:p.error('--id required')
            if c.execute('UPDATE agent_tokens SET revoked=1 WHERE id=?',(a.id,)).rowcount!=1:raise SystemExit('Unknown credential')
            c.execute('INSERT INTO audit(action,detail,created) VALUES(?,?,?)',('agent_credential_revoked',dump({'id':a.id}),now()));return
        source=Path(a.source) if a.source else Path(__file__).parent/'seed/faculty.json'
        bundle=json.loads(source.read_text());reg=json.loads(bundle['state/assessments.json']);progress=json.loads(bundle['state/progress.json']);programme=json.loads(bundle['curriculum/programme.json'])
        if len(programme['weeks'])!=48:raise SystemExit('Expected 48 weeks')
        if reg['assessments'] or reg['revision']!=0 or progress['revision']!=0:raise SystemExit('Non-initial ledger requires explicit reconciliation; not imported')
        if any(w['status']!='NOT_STARTED' or w['evidence'] for w in progress['weeks'].values()):raise SystemExit('Initial progress must not contain inferred achievements')
        c.execute('BEGIN IMMEDIATE')
        old=c.execute('SELECT bundle FROM faculty WHERE id=1').fetchone()
        if old:
            if json.loads(old[0])==bundle:print('Faculty already imported');return
            raise SystemExit('Server already has faculty authority; refusing overwrite')
        c.execute('INSERT INTO faculty VALUES(1,0,?)',(dump(bundle),));c.execute('INSERT INTO audit(action,detail,created) VALUES(?,?,?)',('faculty_authority_imported',dump({'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'revision':0}),now()))
    print('Faculty authority imported; existing personal study records retained')

def main():
    p=argparse.ArgumentParser();p.add_argument('command',choices=['setup-code','reset-password','restore']);p.add_argument('--archive');p.add_argument('--target');args=p.parse_args();data=Path(os.environ.get('PORTAL_DATA','/data'))
    if args.command=='restore':
        if not args.archive or not args.target:p.error('restore requires --archive and --target')
        restore(args.archive,args.target);return
    if args.command=='setup-code':
        with sqlite3.connect(data/'portal.sqlite3') as c:
            if c.execute("SELECT 1 FROM meta WHERE key='password_hash'").fetchone():raise SystemExit('Setup is complete. Use reset-password if needed.')
        print((data/'setup.code').read_text());return
    pw=getpass.getpass('New password (12+ characters): ')
    if len(pw)<12 or len(pw)>256 or pw!=getpass.getpass('Repeat password: '):raise SystemExit('Passwords must match and contain 12–256 characters.')
    with sqlite3.connect(data/'portal.sqlite3') as c:
        c.execute("INSERT INTO meta VALUES('password_hash',?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",(generate_password_hash(pw),))
        c.execute("INSERT INTO meta VALUES('generation',?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",(secrets.token_hex(24),));c.execute('DELETE FROM attempts')
    print('Password changed. Existing sessions are invalidated.')
if __name__=='__main__':
    import sys
    if len(sys.argv)>1 and sys.argv[1] in ['issue-agent','revoke-agent','list-agents','import-faculty']:agent_admin()
    else:main()
