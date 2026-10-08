#!/usr/bin/env python3
"""Mac client. Credentials stay in private local files; request bodies come from files/stdin."""
import argparse,json,os,subprocess,sys,urllib.request,urllib.error
from pathlib import Path

def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('command',choices=['tunnel','request','provision','revoke'])
 p.add_argument('--role',default='director');p.add_argument('--name');p.add_argument('--assessment',action='append',default=[])
 p.add_argument('--id');p.add_argument('--method',default='GET',choices=['GET','POST']);p.add_argument('--path',default='/context');p.add_argument('--body');p.add_argument('--output')
 p.add_argument('--key',default=str(Path.home()/'.ssh/smarthome_ubuntu'));p.add_argument('--port',type=int,default=18089)
 p.add_argument('--credentials',default=str(Path.home()/'.ssh/agentic-university'))
 a=p.parse_args();ssh=['ssh','-i',a.key,'-o','IdentitiesOnly=yes','-o','BatchMode=yes']
 if a.command=='tunnel':
  return subprocess.call(ssh+['-N','-o','ExitOnForwardFailure=yes','-o','ServerAliveInterval=30','-L',f'127.0.0.1:{a.port}:127.0.0.1:8089','legion@192.168.0.30'])
 import shlex
 if a.command in ['provision','revoke']:
  cmd=['docker','compose','exec','-T','portal','python','manage.py']
  if a.command=='revoke':
   if not a.id:p.error('--id required')
   cmd+=['revoke-agent','--id',a.id]
  else:
   if a.role not in ['director','lecturer','tutor','materials','assessment-designer','marker','research','citation-reviewer']:p.error('Unknown role')
   folder=Path(a.credentials);folder.mkdir(parents=True,exist_ok=True,mode=0o700);dest=folder/(a.name or a.role)
   if dest.exists():p.error('Credential file exists. Revoke and remove it before provisioning a replacement.')
   if dest.parent!=folder:p.error('Name must be a simple filename')
   cmd+=['issue-agent','--name',a.name or a.role,'--role',a.role]
   for aid in a.assessment:cmd+=['--assessment',aid]
  result=subprocess.run(ssh+['legion@192.168.0.30','cd /home/legion/agentic-university-portal && '+shlex.join(cmd)],capture_output=True,text=True)
  if result.returncode:raise SystemExit(result.stderr.strip() or 'Remote administration failed')
  if a.command=='provision':
   value=json.loads(result.stdout)
   fd=os.open(dest,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
   with os.fdopen(fd,'w') as f:json.dump(value,f)
   print('Saved credential:',dest,'Role:',a.role,'ID:',value['id'])
  else:print('Credential revoked')
  return 0
 credential=Path(a.credentials)/(a.name or a.role)
 value=json.loads(credential.read_text())
 if not a.path.startswith('/') or '?' in a.path or '..' in a.path:p.error('Use an API-relative path such as /context')
 data=(sys.stdin.buffer.read() if a.body=='-' else Path(a.body).read_bytes()) if a.body else None
 req=urllib.request.Request(f'http://127.0.0.1:{a.port}/api/agent/v1'+a.path,data=data,method=a.method,headers={'Authorization':'Bearer '+value['token'],'Content-Type':'application/json'})
 try:
  with urllib.request.urlopen(req,timeout=120) as r:raw=r.read()
 except urllib.error.HTTPError as e:raise SystemExit(f'HTTP {e.code}: '+e.read().decode())
 if a.output:
  fd=os.open(a.output,os.O_WRONLY|os.O_CREAT|os.O_TRUNC,0o600)
  with os.fdopen(fd,'wb') as f:f.write(raw)
 else:
  try:print(json.dumps(json.loads(raw),indent=2))
  except (ValueError,UnicodeDecodeError):p.error('Binary download requires --output')
 return 0
if __name__=='__main__':sys.exit(main())
