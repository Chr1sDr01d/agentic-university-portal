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
    print('Restored database and uploads. Start the portal and sign in with your existing password.')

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
if __name__=='__main__':main()
