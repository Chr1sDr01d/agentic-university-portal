#!/usr/bin/env python3
"""Run on the Mac to copy Student Work to the server's next GitHub backup."""
import argparse,hashlib,json,os,subprocess,tarfile,tempfile
from pathlib import Path

EXCLUDE={'University Portal','.git','.DS_Store','__pycache__','.pytest_cache','.venv','venv','node_modules','First Sign-In.md','.ssh','.aws','.codex','.agents'}
REMOTE='''import fcntl,pathlib,shutil,tarfile,tempfile
root=pathlib.Path.home()/'university-backups'
with (root/'run.lock').open('w') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 with tempfile.TemporaryDirectory(dir=root) as tmp:
  with tarfile.open(root/'local-incoming.tar') as archive:
   for member in archive.getmembers():
    parts=pathlib.Path(member.name).parts
    if not parts or parts[0]!='local-student-work' or '..' in parts or not(member.isfile() or member.isdir()):raise ValueError('Invalid archive')
   archive.extractall(tmp,filter='data')
  dest=root/'records/local-student-work'
  if dest.exists():shutil.rmtree(dest)
  shutil.copytree(pathlib.Path(tmp)/'local-student-work',dest)
 (root/'local-incoming.tar').unlink()
print('Local Student Work copied. The next successful GitHub backup will include it.')
'''

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--source',type=Path,default=Path(__file__).resolve().parents[2]);a=p.parse_args()
 ssh=['-i',str(Path.home()/'.ssh/smarthome_ubuntu'),'-o','IdentitiesOnly=yes','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes']
 with tempfile.TemporaryDirectory() as tmp:
  archive=Path(tmp)/'local.tar';manifest={}
  with tarfile.open(archive,'w') as tar:
   for base,dirs,files in os.walk(a.source,followlinks=False):
    dirs[:]=sorted(d for d in dirs if d not in EXCLUDE and not (Path(base)/d).is_symlink())
    for name in sorted(files):
     path=Path(base)/name
     if name in EXCLUDE or name.startswith('.env') or path.suffix in {'.key','.pem'}:continue
     if path.is_symlink():raise ValueError('Symlink must be reviewed before backup: '+str(path))
     if path.stat().st_size>=95*1024*1024:raise ValueError('File needs separate large-file storage: '+str(path))
     rel=str(path.relative_to(a.source));manifest[rel]=hashlib.sha256(path.read_bytes()).hexdigest();tar.add(path,arcname='local-student-work/'+rel)
   info=Path(tmp)/'snapshot-manifest.json';info.write_text(json.dumps({'files':manifest},indent=2)+'\n');tar.add(info,arcname='local-student-work/snapshot-manifest.json')
  subprocess.run(['scp',*ssh,str(archive),'legion@192.168.0.30:/home/legion/university-backups/local-incoming.tar'],check=True)
  subprocess.run(['ssh',*ssh,'legion@192.168.0.30','python3 -'],input=REMOTE,text=True,check=True)
if __name__=='__main__':main()
