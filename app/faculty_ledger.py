"""Local single-writer assessment ledger. Python 3.10+, standard library only."""
from pathlib import Path
import argparse, json, hashlib, shutil, datetime, csv, io

def digest(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def now(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def band(n):
    return next(label for floor,label in [(70,'Distinction'),(60,'Merit'),(50,'Competent'),(40,'Pass'),(0,'Rework required')] if n>=floor)
def save(p,o):
    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
    tmp=p.with_suffix(p.suffix+'.tmp');tmp.write_text(json.dumps(o,indent=2)+'\n');tmp.replace(p)

class Ledger:
    def __init__(self,root):
        self.root=Path(root).resolve();self.path=self.root/'state/assessments.json'
        self.data=json.loads(self.path.read_text())
    def entry(self,id):
        if id not in self.data['assessments']: raise ValueError('Unknown assessment')
        return self.data['assessments'][id]
    def check(self,expected):
        if json.loads(self.path.read_text())['revision']!=expected or self.data['revision']!=expected:
            raise ValueError('Stale revision; reload and reconcile')
    def commit(self,id,action,expected):
        self.check(expected);self.data['revision']+=1
        event={'timestamp':now(),'revision':self.data['revision'],'assessment_id':id,'action':action}
        self.entry(id)['history'].append(event);save(self.path,self.data)
        with (self.root/'state/events.jsonl').open('a') as f:f.write(json.dumps(event)+'\n')
    def create(self,id,expected):
        self.check(expected)
        if not id or any(c not in 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_' for c in id):raise ValueError('Invalid ID')
        if id in self.data['assessments']:raise ValueError('ID already exists')
        self.data['assessments'][id]={'state':'DRAFT','attempt':1,'history':[],'attempts':[],'released':False}
        self.commit(id,'DRAFT',expected)
    def verify(self,e):
        for name,sha in e.get('contract',{}).items():
            if digest(self.root/name)!=sha:raise ValueError('Frozen contract modified')
        if e['state'] in ['SUBMITTED','MARKED','FEEDBACK','CLOSED']:
            a=e['attempts'][-1]
            for name,sha in a['manifest'].items():
                if digest(self.root/a['submission']/name)!=sha:raise ValueError('Submission modified')
            if 'report' in a and digest(self.root/a['report'])!=a['report_sha256']:
                raise ValueError('Marking report modified')
    def activate(self,id,expected,brief=None,rubric=None,scheme=None):
        self.check(expected);e=self.entry(id)
        if e['state'] not in ['DRAFT','RESUBMISSION']:raise ValueError('Activation not allowed')
        if e['state']=='DRAFT':
            paths=[Path(x) for x in [brief,rubric,scheme]]
            if any(not p.is_file() or not p.read_bytes() for p in paths):raise ValueError('Missing contract')
            r=json.loads(paths[1].read_text());cs=r['criteria']
            if r.get('status')!='INSTANTIATED' or sum(c['weight'] for c in cs)!=100:raise ValueError('Instantiate a 100-point rubric')
            if len({c['id'] for c in cs})!=len(cs) or any(c['weight']<=0 or not c.get('success_evidence') or not c.get('descriptors') for c in cs):raise ValueError('Invalid criteria')
            dest=self.root/'state/records'/id/'contract';dest.mkdir(parents=True,exist_ok=False)
            for p,n in zip(paths,['brief.md','rubric.json','scheme.md']):shutil.copyfile(p,dest/n)
            e['contract']={str(p.relative_to(self.root)):digest(p) for p in dest.iterdir()}
            e['rubric']=str((dest/'rubric.json').relative_to(self.root))
        else:
            self.verify(e)
            if any(x is not None for x in [brief,rubric,scheme]):raise ValueError('Cannot replace frozen resubmission contract')
            e['attempt']+=1
        e['state']='ACTIVE_ASSESSMENT';self.commit(id,e['state'],expected)
    def submit(self,id,expected,source):
        self.check(expected);e=self.entry(id)
        if e['state']!='ACTIVE_ASSESSMENT':raise ValueError('Only active work can be submitted')
        self.verify(e);source=Path(source).resolve()
        if not source.is_dir():raise ValueError('Submission must be a directory')
        dest=self.root/'state/records'/id/f"attempt-{e['attempt']}"/'submission'
        if source==self.root or source in dest.parents:raise ValueError('Cannot snapshot a parent of the destination')
        files=list(source.rglob('*'))
        if any(p.is_symlink() for p in files):raise ValueError('Submission symlinks are not accepted')
        if not any(p.is_file() for p in files):raise ValueError('Empty submission')
        shutil.copytree(source,dest)
        manifest={str(p.relative_to(dest)):digest(p) for p in dest.rglob('*') if p.is_file()}
        e['attempts'].append({'number':e['attempt'],'submitted_at':now(),'submission':str(dest.relative_to(self.root)),'manifest':manifest})
        e['state']='SUBMITTED';self.commit(id,e['state'],expected)
    def mark(self,id,expected,report):
        self.check(expected);e=self.entry(id)
        if e['state']!='SUBMITTED':raise ValueError('Only submitted work can be marked')
        self.verify(e);r=json.loads(Path(report).read_text());criteria=json.loads((self.root/e['rubric']).read_text())['criteria'];a=e['attempts'][-1]
        if r.get('assessment_id')!=id or r.get('attempt')!=e['attempt']:raise ValueError('Wrong assessment or attempt')
        rows=r['criteria']
        if len(rows)!=len(criteria) or {x['id'] for x in rows}!={x['id'] for x in criteria}:raise ValueError('Criterion coverage mismatch')
        total=0
        for c in criteria:
            row=next(x for x in rows if x['id']==c['id']);score=row['score']
            if not isinstance(score,(int,float)) or isinstance(score,bool) or not 0<=score<=c['weight']:raise ValueError('Score out of bounds')
            if not row.get('justification') or not row.get('evidence'):raise ValueError('Evidence and rationale required')
            for ev in row['evidence']:
                name=ev['file']
                if name not in a['manifest']:raise ValueError('Evidence file not in submission')
                if ev.get('missing'):
                    if not ev.get('expected') or not ev.get('searched'):raise ValueError('Explain missing evidence and search')
                else:
                    lines=(self.root/a['submission']/name).read_text().splitlines();lo=ev['start_line'];hi=ev.get('end_line',lo)
                    if not 1<=lo<=hi<=len(lines) or not ev.get('quote') or ev['quote'] not in '\n'.join(lines[lo-1:hi]):raise ValueError('Evidence quote/line mismatch')
            total+=score
        dest=self.root/'state/records'/id/f"attempt-{e['attempt']}"/'marking.json'
        if dest.exists():raise ValueError('Marking record already exists')
        r.update(raw_score=total,recorded_score=min(total,40) if e['attempt']>1 else total,classification=band(total))
        save(dest,r);a.update(raw_score=total,recorded_score=r['recorded_score'],classification=band(total),report=str(dest.relative_to(self.root)),report_sha256=digest(dest))
        e['state']='MARKED';self.commit(id,e['state'],expected)
    def transition(self,id,expected,target):
        self.check(expected);e=self.entry(id);self.verify(e)
        allowed={'MARKED':['FEEDBACK'],'FEEDBACK':['RESUBMISSION','CLOSED']}
        if target not in allowed.get(e['state'],[]):raise ValueError('Illegal transition')
        if target=='RESUBMISSION' and e['attempt']>=2:raise ValueError('One assessed resubmission maximum under initial policy')
        e['state']=target;self.commit(id,target,expected)
    def release(self,id,expected):
        self.check(expected);e=self.entry(id);self.verify(e)
        if e['state']!='CLOSED':raise ValueError('Close before releasing solutions')
        e['released']=True;self.commit(id,'SOLUTION_RELEASE',expected)
    def export(self):
        out=io.StringIO();w=csv.writer(out);w.writerow(['assessment_id','attempt','raw_score','recorded_score','classification','status','evidence_path'])
        for id,e in self.data['assessments'].items():
            for a in e['attempts']:
                if 'raw_score' in a:w.writerow([id,a['number'],a['raw_score'],a['recorded_score'],a['classification'],e['state'],a['report']])
        (self.root/'state/grades.csv').write_text(out.getvalue())

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',default=str(Path(__file__).resolve().parents[1]));sub=p.add_subparsers(dest='command',required=True)
    for name in ['draft','activate','submit','mark','feedback','resubmit','close','release']:
        q=sub.add_parser(name);q.add_argument('id');q.add_argument('--expected-revision',type=int,required=True)
        if name=='activate':
            for arg in ['brief','rubric','scheme']:q.add_argument('--'+arg)
        if name=='submit':q.add_argument('--source',required=True)
        if name=='mark':q.add_argument('--report',required=True)
    sub.add_parser('export');sub.add_parser('status');a=p.parse_args();l=Ledger(a.root)
    try:
        if a.command=='status':print(json.dumps(l.data,indent=2));return
        if a.command=='export':l.export();print('Grade export updated');return
        x=(a.id,a.expected_revision)
        if a.command=='draft':l.create(*x)
        elif a.command=='activate':l.activate(*x,a.brief,a.rubric,a.scheme)
        elif a.command=='submit':l.submit(*x,a.source)
        elif a.command=='mark':l.mark(*x,a.report)
        elif a.command=='release':l.release(*x)
        else:l.transition(*x,{'feedback':'FEEDBACK','resubmit':'RESUBMISSION','close':'CLOSED'}[a.command])
        print(json.dumps({'revision':l.data['revision'],'assessment':a.id,'state':l.entry(a.id)['state']}))
    except (ValueError,KeyError,TypeError,OSError) as err:p.exit(1,str(err)+'\n')
if __name__=='__main__':main()
