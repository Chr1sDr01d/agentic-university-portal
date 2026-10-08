#!/usr/bin/env python3
"""Run on the Ubuntu host: snapshot the portal, then commit/push two private repos."""
import argparse, datetime, fcntl, json, os, shutil, subprocess, tarfile, tempfile, urllib.error, urllib.request
from pathlib import Path

CODE_PATHS=['app','backup','tests','tools','AGENT-API.md','UPGRADE.md','Brand','Dockerfile','compose.yaml','requirements.txt','README.md','VALIDATION.md','DEPLOYMENT.md','.env.example','.gitignore','.dockerignore']

def run(*args,cwd=None,**kwargs):
    return subprocess.run(args,cwd=cwd,check=True,**kwargs)

def git(repo,*args):
    return run('git',*args,cwd=repo,stdout=subprocess.PIPE,text=True).stdout.strip()

def snapshot_code(source,target):
    for name in CODE_PATHS:
        src=source/name;dst=target/name
        if not src.exists(): raise ValueError('Missing source: '+name)
        if dst.is_dir():shutil.rmtree(dst)
        elif dst.exists():dst.unlink()
        if src.is_dir():
            shutil.copytree(src,dst,ignore=shutil.ignore_patterns('__pycache__','.pytest_cache','.DS_Store','.git','.env','*.sqlite3*','*.key','*.pem','First Sign-In.md'),symlinks=True)
        else:shutil.copy2(src,dst)

def check_private(owner,name):
    # Only used after initial authenticated verification of repo ownership/privacy.
    # If a repository becomes publicly visible, stop before sending further work.
    try:
        with urllib.request.urlopen('https://api.github.com/repos/'+owner+'/'+name,timeout=30) as r:
            value=json.load(r)
        if not value.get('private'):raise RuntimeError('Backup repository is publicly visible; stopping')
    except urllib.error.HTTPError as e:
        if e.code!=404:raise

def publish(repo,url,message):
    if git(repo,'remote','get-url','origin')!=url:raise ValueError('Unexpected remote')
    for p in repo.rglob('*'):
        if '.git' in p.relative_to(repo).parts:continue
        if p.is_symlink():raise ValueError('Symlinks are not supported in backup snapshots')
        if p.is_file() and p.stat().st_size>=95*1024*1024:raise ValueError('File too large for GitHub: '+str(p.relative_to(repo)))
    git(repo,'add','--all')
    if git(repo,'status','--porcelain'):git(repo,'commit','-m',message)
    # No force pushes, reset or history rewriting. Retry pending commits on next run.
    git(repo,'push','origin','HEAD:main')
    return git(repo,'rev-parse','HEAD')

def main():
    p=argparse.ArgumentParser();p.add_argument('--root',default=str(Path.home()/'university-backups'));p.add_argument('--source',default=str(Path.home()/'agentic-university-portal'));p.add_argument('--prepare-only',action='store_true');a=p.parse_args()
    root,source=Path(a.root),Path(a.source);root.mkdir(mode=0o700,parents=True,exist_ok=True)
    with (root/'run.lock').open('w') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        status=root/'status.json';previous=json.loads(status.read_text()) if status.exists() else {}
        try:
            config=json.loads((root/'config.json').read_text())
            repos={k:root/k for k in ['code','records']}
            for kind,repo in repos.items():
                if not (repo/'.git').is_dir():raise ValueError('Backup Git repository is not initialised: '+kind)
            with tempfile.TemporaryDirectory(dir=root) as tmp:
                tmp=Path(tmp);archive=tmp/'snapshot.tar'
                with archive.open('wb') as out:
                    run('docker','exec','agentic-university-portal-1','python','/app/git_backup.py','export','--stdout',stdout=out)
                with tarfile.open(archive) as tar:
                    for member in tar.getmembers():
                        parts=Path(member.name).parts
                        if not parts or parts[0]!='portal' or '..' in parts or not(member.isfile() or member.isdir()):raise ValueError('Invalid snapshot archive')
                    tar.extractall(tmp,filter='data')
                destination=repos['records']/'portal'
                if destination.exists():shutil.rmtree(destination)
                shutil.copytree(tmp/'portal',destination)
            snapshot_code(source,repos['code'])
            if a.prepare_only:
                print('Prepared code and study snapshots locally; nothing uploaded.');return
            stamp=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
            for kind in repos:check_private(config['owner'],config[kind])
            code=publish(repos['code'],config['code_url'],'Portal source backup '+stamp)
            (repos['records']/'application-version.json').write_text(json.dumps({'repository':config['code_url'],'commit':code},indent=2)+'\n')
            records=publish(repos['records'],config['records_url'],'Study records backup '+stamp)
            result={'last_success':stamp,'code_commit':code,'records_commit':records,'error':None}
            print('Both GitHub backups confirmed: '+stamp)
        except Exception as e:
            result={**previous,'last_attempt':datetime.datetime.now(datetime.timezone.utc).isoformat(),'error':str(e)}
            status.write_text(json.dumps(result,indent=2)+'\n');raise
        status.write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':main()
