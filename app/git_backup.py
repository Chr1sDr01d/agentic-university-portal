"""Credential-free, versionable study backup. No web endpoint or database writes."""
import argparse, hashlib, json, re, shutil, sqlite3, sys, tarfile, tempfile
from pathlib import Path

TABLES = {
    'checks': ['topic','task','done','revision','updated'],
    'notes': ['topic','body','revision','updated'],
    'note_history': ['id','topic','body','revision','created'],
    'submissions': ['id','topic','attempt','assistance','created'],
    'files': ['id','submission_id','name','sha256','size'],
    'audit': ['id','action','detail','created'],
}

LEGACY_TABLES=dict(TABLES)
from learning import TABLES as LEARNING_TABLES
TABLES.update(LEARNING_TABLES)

def digest(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''): h.update(chunk)
    return h.hexdigest()

def write_json(path,value):
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2,sort_keys=True)+'\n',encoding='utf8')

def export(data,target):
    data,target=Path(data),Path(target)
    if target.exists() and any(target.iterdir()): raise ValueError('Export target must be empty')
    target.mkdir(parents=True,exist_ok=True)
    # SQLite backup API includes committed WAL transactions. Uploads are immutable
    # and written before their DB transaction commits, so the snapshot defines them.
    with tempfile.TemporaryDirectory() as tmp:
        with sqlite3.connect((data/'portal.sqlite3').resolve().as_uri()+'?mode=ro',uri=True) as src, sqlite3.connect(Path(tmp)/'snapshot') as snap:
            src.backup(snap)
            if snap.execute('PRAGMA integrity_check').fetchone()[0]!='ok': raise ValueError('Database integrity failed')
            version=snap.execute("SELECT value FROM meta WHERE key='schema_version'").fetchone()[0]
            if version not in ('1','2'): raise ValueError('Unsupported schema')
            selected=TABLES if version=='2' else LEGACY_TABLES
            snap.row_factory=sqlite3.Row
            tables={t:[dict(r) for r in snap.execute(f'SELECT {",".join(cols)} FROM {t} ORDER BY {",".join(cols)}')] for t,cols in selected.items()}
    write_json(target/'records.json',{'format':'portal-git-backup-v'+version,'schema_version':int(version),'tables':tables})
    (target/'uploads').mkdir()
    for row in tables['files']:
        fid=row['id']
        if not re.fullmatch('[a-f0-9]{32}',fid): raise ValueError('Invalid file id')
        src=data/'uploads'/fid
        if src.is_symlink() or src.stat().st_size!=row['size'] or digest(src)!=row['sha256']: raise ValueError('Submission checksum failed')
        shutil.copyfile(src,target/'uploads'/fid)
    (target/'notes').mkdir()
    for row in tables['notes']:
        if not re.fullmatch('[A-Za-z0-9_-]+',row['topic']): raise ValueError('Invalid note topic')
        (target/'notes'/(row['topic']+'.md')).write_text(row['body'],encoding='utf8')
    write_json(target/'manifest.json',{'format':'portal-git-manifest-v1','files':{str(p.relative_to(target)):digest(p) for p in sorted(target.rglob('*')) if p.is_file()}})

def restore(source,target):
    source,target=Path(source),Path(target)
    if target.exists() and any(target.iterdir()): raise ValueError('Restore requires an empty target; never overwrite live data')
    manifest=json.loads((source/'manifest.json').read_text())
    if manifest.get('format')!='portal-git-manifest-v1': raise ValueError('Unsupported manifest')
    for name,sha in manifest['files'].items():
        if not (name=='records.json' or re.fullmatch(r'(uploads/[a-f0-9]{32}|notes/[A-Za-z0-9_-]+\.md)',name)): raise ValueError('Invalid backup path')
        path=source/name
        if path.is_symlink() or digest(path)!=sha: raise ValueError('Backup checksum failed')
    if 'records.json' not in manifest['files']: raise ValueError('Missing records')
    records=json.loads((source/'records.json').read_text())
    version=records.get('schema_version')
    selected=LEGACY_TABLES if version==1 else TABLES
    if version not in (1,2) or records.get('format')!='portal-git-backup-v'+str(version) or set(records['tables'])!=set(selected): raise ValueError('Unsupported records')
    for t,cols in selected.items():
        if any(set(r)!=set(cols) for r in records['tables'][t]): raise ValueError('Invalid record columns')
    for r in records['tables']['files']:
        if not re.fullmatch('[a-f0-9]{32}',r['id']) or manifest['files'].get('uploads/'+r['id'])!=r['sha256']: raise ValueError('Missing or corrupt submission')
        if (source/'uploads'/r['id']).stat().st_size!=r['size']: raise ValueError('File size mismatch')
    from server import create_app
    # Build in a temporary sibling and publish only after every check succeeds.
    target.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        staged=Path(tmp)/'data'
        create_app(staged)
        with sqlite3.connect(staged/'portal.sqlite3') as db:
            db.execute('PRAGMA foreign_keys=ON')
            for t in reversed(list(selected)):db.execute(f'DELETE FROM {t}')
            for t,cols in selected.items():
                db.executemany(f'INSERT INTO {t} ({",".join(cols)}) VALUES ({",".join("?" for _ in cols)})',[[r[c] for c in cols] for r in records['tables'][t]])
            if db.execute('PRAGMA foreign_key_check').fetchall(): raise ValueError('Invalid submission references')
        for r in records['tables']['files']: shutil.copyfile(source/'uploads'/r['id'],staged/'uploads'/r['id'])
        if target.exists(): target.rmdir()
        staged.rename(target)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('command',choices=['export','restore']);p.add_argument('--data',default='/data');p.add_argument('--target');p.add_argument('--source');p.add_argument('--stdout',action='store_true');a=p.parse_args()
    if a.command=='export' and a.stdout:
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(tmp)/'portal';export(a.data,out)
            with tarfile.open(fileobj=sys.stdout.buffer,mode='w|') as tar:
                tar.add(out,arcname='portal')
    elif a.command=='export' and a.target: export(a.data,a.target)
    elif a.command=='restore' and a.source and a.target: restore(a.source,a.target)
    else: p.error('export requires --target or --stdout; restore requires --source and --target')
if __name__=='__main__': main()
