import io,json,sqlite3,sys,subprocess,os,hashlib
from pathlib import Path
import pytest
from test_portal import portal
from server import create_app
from learning import credential, dump
from git_backup import export,restore

@pytest.fixture
def faculty(portal,monkeypatch):
 app,c,h,path,pw=portal
 with app.extensions['portal_db']() as db:
  bundle=json.loads((Path(__file__).parents[1]/'app/seed/faculty.json').read_text())
  db.execute('INSERT INTO faculty VALUES(1,0,?)',(dump(bundle),))
 monkeypatch.setenv('PORTAL_AGENT_API','true');agent=create_app(path/'data');agent.config['TESTING']=True
 def client(role,assignments=[]):
  ident,token=credential(path/'data',role,role,assignments)
  return agent.test_client(),{'Authorization':'Bearer '+token},ident
 return portal,client

def decision(c,h,revision,action,**kw):return c.post('/api/agent/v1/decisions',headers=h,json=dict(revision=revision,request_id=f'{revision}-{action}',action=action,reason='Validated evidence and policy',**kw))
def propose(c,h,kind,target,payload):
 r=c.post('/api/agent/v1/proposals',headers=h,json=dict(kind=kind,target=target,payload=payload));assert r.status_code==201,r.json
 return r.json['id']

def test_lecture_progress_and_quiz_isolation(portal):
 app,c,h,path,pw=portal;lid='S1-W01-L01'
 assert c.put('/api/check',headers=h,json=dict(topic='S1-W01',task='lecture',done=True,revision=0)).status_code==200
 assert not c.get('/api/learning').json['lecture_progress']
 for rev,done in [(0,True),(1,False)]:assert c.put(f'/api/lectures/{lid}/progress',headers=h,json=dict(done=done,revision=rev)).json['revision']==rev+1
 assert c.put(f'/api/lectures/{lid}/progress',headers=h,json=dict(done=True,revision=0)).status_code==409
 q=c.get(f'/api/lectures/{lid}/quiz').json
 assert all('answer' not in x and 'explanation' not in x for x in q['questions'])
 before=c.get('/api/grades').json
 payload=dict(request_id='once',version=q['version'],answers={x['id']:0 for x in q['questions']})
 r=c.post(f'/api/lectures/{lid}/attempts',headers=h,json=payload);assert r.status_code==201
 assert r.json['result']['total']==5 and r.json['result']['questions'][0]['explanation']
 assert c.post(f'/api/lectures/{lid}/attempts',headers=h,json=payload).status_code==200
 assert c.post(f'/api/lectures/{lid}/attempts',headers=h,json={**payload,'request_id':'retry'}).status_code==201
 assert len(c.get('/api/learning').json['quiz_attempts'])==2
 assert c.get('/api/grades').json==before
 assert c.get('/api/state').json['checks'][0]['done']==1
 assert c.post(f'/api/lectures/{lid}/attempts',headers=h,json={**payload,'request_id':'bad','answers':{'q1':True}}).status_code==400
 assert c.post(f'/api/lectures/{lid}/attempts',headers=h,json={**payload,'request_id':'stale','version':0}).status_code==409

def test_feedback_and_backup(faculty):
 (app,c,h,path,pw),clients=faculty;lid='S1-W01-L01'
 payload=dict(request_id='feedback1',version=1,clarity=3,difficulty=4,comment='More worked examples please')
 assert c.post(f'/api/lectures/{lid}/feedback',headers=h,json=payload).status_code==201
 assert c.post(f'/api/lectures/{lid}/feedback',headers=h,json=payload).status_code==200
 d,dh,_=clients('director');m,mh,_=clients('materials')
 pid=propose(m,mh,'material',lid,dict(version=1,title='Additional explanation',body='New **practice** material.'))
 assert decision(m,mh,0,'accept-proposal',proposal_id=pid).status_code==403
 assert decision(d,dh,0,'accept-proposal',proposal_id=pid).status_code==200
 assert not c.get('/api/learning').json['lectures'][0]['quiz_available']
 mid=c.get('/api/learning').json['published_materials'][0]['id']
 assert c.get('/api/published/'+mid).data==b'New **practice** material.'
 export(path/'data',path/'newbackup');restore(path/'newbackup',path/'restored2')
 with sqlite3.connect(path/'restored2/portal.sqlite3') as db:
  assert db.execute('SELECT count(*) FROM lecture_feedback').fetchone()[0]==1
  assert db.execute('SELECT count(*) FROM material_versions').fetchone()[0]==1
  assert db.execute('SELECT revision FROM faculty').fetchone()[0]==1
  assert db.execute('SELECT count(*) FROM agent_tokens').fetchone()[0]==0
 assert c.get('/api/export').json['lecture_feedback'][0]['comment']==payload['comment']
 assert 'faculty' not in c.get('/api/export').json

def test_agent_boundary_and_revocation(faculty):
 (app,c,h,path,pw),clients=faculty
 d,dh,did=clients('director');m,mh,mid=clients('marker',['S1-W01-PORTFOLIO']);t,th,_=clients('tutor')
 assert c.get('/api/agent/v1/context',headers=dh).status_code==404
 assert d.get('/api/state',headers=dh).status_code==404
 assert d.get('/api/agent/v1/context').status_code==401
 assert m.get('/api/agent/v1/context',headers=mh).status_code==403
 assert t.get('/api/agent/v1/faculty',headers=th).status_code==403
 assert m.get('/api/agent/v1/assessments/OTHER/packet',headers=mh).status_code==403
 assert d.get('/api/agent/v1/context',headers=dh).status_code==200
 with app.extensions['portal_db']() as db:db.execute('UPDATE agent_tokens SET revoked=1 WHERE id=?',(did,))
 assert d.get('/api/agent/v1/context',headers=dh).status_code==401

def test_assessment_lifecycle_evidence_and_idempotence(faculty):
 (app,c,h,path,pw),clients=faculty;aid='S1-W01-PORTFOLIO'
 d,dh,_=clients('director');designer,ah,_=clients('assessment-designer');m,mh,_=clients('marker',[aid])
 rubric={'status':'INSTANTIATED','criteria':[dict(id='C1',weight=100,success_evidence='Explanation in report',descriptors={'pass':'Supported reasoning'})]}
 pid=propose(designer,ah,'assessment',aid,dict(brief='Independent report, self paced. Explain a concept. AI conceptual help allowed.',rubric=rubric,scheme='Award points for supported reasoning.'))
 assert decision(d,dh,0,'accept-proposal',proposal_id=pid).status_code==200
 assert decision(d,dh,0,'accept-proposal',proposal_id=pid).status_code==200
 assert decision(d,dh,0,'activate',assessment_id=aid).status_code==409
 assert decision(d,dh,1,'activate',assessment_id=aid).status_code==200
 r=c.post('/api/submissions',headers=h,data={'topic':'S1-W01','assistance':'Conceptual help only','files':(io.BytesIO(b'Independent explanation\n'), 'report.txt')});sid=r.json['id']
 assert decision(d,dh,2,'link-submission',assessment_id=aid,submission_id=sid).status_code==200
 packet=m.get(f'/api/agent/v1/assessments/{aid}/packet',headers=mh);assert packet.status_code==200
 assert 'progress' not in packet.json and 'learning' not in packet.json
 f=packet.json['files'][0]
 assert m.get(f'/api/agent/v1/assessments/{aid}/files/{f["id"]}',headers=mh).data==b'Independent explanation\n'
 report=dict(assessment_id=aid,attempt=1,criteria=[dict(id='C1',score=65,justification='Reasoning supported',evidence=[dict(file='report.txt',start_line=1,quote='Wrong quotation')])])
 pid=propose(m,mh,'mark',aid,report)
 assert decision(d,dh,3,'accept-proposal',proposal_id=pid).status_code==400
 report['criteria'][0]['evidence'][0]['quote']='Independent explanation'
 pid=propose(m,mh,'mark',aid,report)
 assert decision(d,dh,3,'accept-proposal',proposal_id=pid).status_code==200
 assert c.get('/api/grades').json['assessments'][0]['reports']==[]
 assert decision(d,dh,4,'release-solutions',assessment_id=aid).status_code==400
 assert decision(d,dh,4,'feedback',assessment_id=aid).status_code==200
 assert c.get('/api/grades').json['assessments'][0]['reports'][0]['recorded_score']==65
 assert decision(d,dh,5,'resubmit',assessment_id=aid).status_code==200
 assert c.get('/api/grades').json['assessments'][0]['reports'][0]['recorded_score']==65
 assert decision(d,dh,6,'activate',assessment_id=aid).status_code==200
 assert decision(d,dh,7,'link-submission',assessment_id=aid,submission_id=sid).status_code==409
 r=c.post('/api/submissions',headers=h,data={'topic':'S1-W01','assistance':'Independent corrections','files':(io.BytesIO(b'Independent explanation revised\n'), 'report.txt')})
 assert decision(d,dh,7,'link-submission',assessment_id=aid,submission_id=r.json['id']).status_code==200
 report['attempt']=2;report['criteria'][0]['score']=80
 pid=propose(m,mh,'mark',aid,report)
 assert decision(d,dh,8,'accept-proposal',proposal_id=pid).status_code==200
 assert decision(d,dh,9,'feedback',assessment_id=aid).status_code==200
 reports=c.get('/api/grades').json['assessments'][0]['reports']
 assert len(reports)==2 and reports[-1]['raw_score']==80 and reports[-1]['recorded_score']==40
 assert decision(d,dh,10,'resubmit',assessment_id=aid).status_code==400
 assert decision(d,dh,10,'close',assessment_id=aid).status_code==200
 assert decision(d,dh,11,'release-solutions',assessment_id=aid).status_code==200


def test_initial_import_is_safe(portal):
 app,c,h,path,pw=portal
 env={**os.environ,'PORTAL_DATA':str(path/'data')}
 command=[sys.executable,str(Path(__file__).parents[1]/'app/manage.py'),'import-faculty']
 assert subprocess.run(command,env=env,capture_output=True).returncode==0
 assert subprocess.run(command,env=env,capture_output=True).returncode==0
 with app.extensions['portal_db']() as db:db.execute("UPDATE faculty SET bundle='{}'")
 assert subprocess.run(command,env=env,capture_output=True).returncode!=0

def test_schema_one_migration_and_unknown_schema(portal):
 app,c,h,path,pw=portal
 assert c.put('/api/check',headers=h,json=dict(topic='S1-W01',task='lecture',done=True,revision=0)).status_code==200
 from learning import TABLES
 with app.extensions['portal_db']() as db:
  for table in reversed(list(TABLES)):db.execute('DROP TABLE '+table)
  db.execute('DROP TABLE agent_tokens')
  db.execute("UPDATE meta SET value='1' WHERE key='schema_version'")
 migrated=create_app(path/'data')
 with migrated.extensions['portal_db']() as db:
  assert db.execute("SELECT done FROM checks WHERE task='lecture'").fetchone()[0]==1
  assert db.execute('SELECT count(*) FROM lecture_progress').fetchone()[0]==0
  assert db.execute('SELECT count(*) FROM lectures').fetchone()[0]==3
  db.execute("UPDATE meta SET value='999' WHERE key='schema_version'")
 with pytest.raises(RuntimeError,match='Unsupported'):create_app(path/'data')

def test_full_backup_revokes_credentials_and_restores_quizzes(faculty):
 (app,c,h,path,pw),clients=faculty
 clients('director');lid='S1-W01-L03'
 q=c.get(f'/api/lectures/{lid}/quiz').json
 assert c.post(f'/api/lectures/{lid}/attempts',headers=h,json=dict(request_id='backupquiz',version=q['version'],answers={x['id']:0 for x in q['questions']})).status_code==201
 archive=path/'full-v2.zip';archive.write_bytes(c.get('/api/backup').data)
 from manage import restore as full_restore
 full_restore(archive,path/'fullrestore')
 with sqlite3.connect(path/'fullrestore/portal.sqlite3') as db:
  assert db.execute('SELECT count(*) FROM agent_tokens WHERE revoked=0').fetchone()[0]==0
  assert db.execute('SELECT count(*) FROM quiz_attempts').fetchone()[0]==1
  assert db.execute('SELECT count(*) FROM faculty').fetchone()[0]==1


def test_future_lecture_and_quiz_publication(faculty):
 (app,c,h,path,pw),clients=faculty
 d,dh,_=clients('director');m,mh,_=clients('materials');a,ah,_=clients('assessment-designer');lid='S1-W02-L01'
 pid=propose(m,mh,'lecture',lid,dict(week='S1-W02',title='A future lecture',body='Reviewed teaching content'))
 assert decision(d,dh,0,'accept-proposal',proposal_id=pid).status_code==200
 qs=json.loads((Path(__file__).parents[1]/'app/seed/lectures.json').read_text())[0]['quiz']
 pid=propose(a,ah,'quiz',lid,dict(version=1,questions=qs))
 assert decision(d,dh,1,'accept-proposal',proposal_id=pid).status_code==200
 assert len(c.get(f'/api/lectures/{lid}/quiz').json['questions'])==5
 assert c.get('/api/learning').json['published_materials'][0]['title']=='A future lecture'
