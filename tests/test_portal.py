import io,json,hashlib,sqlite3,sys,zipfile
from pathlib import Path
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'app'))
from server import create_app
from manage import restore

@pytest.fixture
def portal(tmp_path):
    app=create_app(tmp_path/'data');app.config['TESTING']=True
    client=app.test_client();session=client.get('/api/session').json
    h={'X-CSRF-Token':session['csrf']};pw='correct-horse-study-portal'
    r=client.post('/api/setup',json={'code':(tmp_path/'data/setup.code').read_text(),'password':pw},headers=h)
    assert r.status_code==200
    return app,client,{'X-CSRF-Token':r.json['csrf']},tmp_path,pw

def test_auth_and_csrf(portal):
    app,c,h,path,pw=portal
    anon=app.test_client();assert anon.get('/api/state').status_code==401
    assert anon.get('/api/materials/1').status_code==401
    assert c.put('/api/check',json={}).status_code==403
    assert c.put('/api/check',headers={**h,'Origin':'https://evil.example'},json={}).status_code==403
    assert c.get('/').headers['Content-Security-Policy'].find("script-src 'self'")>=0
    r=c.get('/api/state');assert len(r.json['programme']['weeks'])==48
    assert 'password_hash' not in r.text

def test_checks_conflicts_and_restart(portal):
    app,c,h,path,pw=portal
    payload={'topic':'S1-W01','task':'lecture','done':True,'revision':0}
    assert c.put('/api/check',json=payload,headers=h).status_code==200
    assert c.put('/api/check',json=payload,headers=h).status_code==409
    app2=create_app(path/'data');app2.config['TESTING']=True;c2=app2.test_client();c2.set_cookie('session',c.get_cookie('session').value)
    data=c2.get('/api/state').json;assert data['checks'][0]['done']==1
    assert c.put('/api/check',json={**payload,'topic':'../bad'},headers=h).status_code==400

def test_notes_history_and_conflict(portal):
    app,c,h,path,pw=portal
    assert c.put('/api/notes',json={'topic':'S1-W01','body':'First notes','revision':0},headers=h).status_code==200
    assert c.put('/api/notes',json={'topic':'S1-W01','body':'Second notes','revision':1},headers=h).status_code==200
    assert c.put('/api/notes',json={'topic':'S1-W01','body':'Stale tab','revision':1},headers=h).status_code==409
    assert c.get('/api/notes/S1-W01/history').json['history'][0]['body']=='First notes'
    assert c.get('/api/state').json['notes'][0]['body']=='Second notes'

def test_versioned_upload_download_backup_restore(portal):
    app,c,h,path,pw=portal
    for n in [1,2]:
        r=c.post('/api/submissions',data={'topic':'S1-W01','assistance':'Concept explanation only; writing my own.','files':(io.BytesIO(b'<script>unsafe()</script>'),'../../report.html')},headers=h)
        assert r.status_code==201 and r.json['attempt']==n
    state=c.get('/api/state').json;assert len(state['submissions'])==2
    f=state['files'][0];r=c.get('/api/files/'+f['id']);assert r.data==b'<script>unsafe()</script>'
    assert 'attachment' in r.headers['Content-Disposition'];assert f['sha256']==hashlib.sha256(r.data).hexdigest()
    assert '/' not in f['name'];assert c.get('/api/files/not-a-file').status_code==404
    backup=c.get('/api/backup');archive=path/'backup.zip';archive.write_bytes(backup.data)
    restore(archive,path/'restored');app2=create_app(path/'restored');app2.config['TESTING']=True;c2=app2.test_client();tok=c2.get('/api/session').json['csrf']
    assert c2.post('/api/login',headers={'X-CSRF-Token':tok},json={'password':pw}).status_code==200
    assert len(c2.get('/api/state').json['submissions'])==2
    assert c2.get('/api/files/'+f['id']).data==r.data
    with pytest.raises(ValueError):restore(archive,path/'restored')

def test_password_change_invalidates_other_sessions(portal):
    app,c,h,path,pw=portal
    other=app.test_client();other.set_cookie('session',c.get_cookie('session').value)
    assert c.post('/api/password',json={'current':pw,'password':'another-long-study-password'},headers=h).status_code==200
    assert other.get('/api/state').status_code==401
    assert c.get('/api/state').status_code==200

def test_restore_rejects_traversal(tmp_path):
    archive=tmp_path/'evil.zip'
    with zipfile.ZipFile(archive,'w') as z:z.writestr('../outside','no');z.writestr('manifest.json','{}')
    with pytest.raises(ValueError):restore(archive,tmp_path/'target')
    assert not (tmp_path/'outside').exists()

def test_upload_validation_and_resource_progress(portal):
    app,c,h,path,pw=portal
    assert c.post('/api/submissions',data={'topic':'S1-W01','files':(io.BytesIO(b'a'),'a.txt')},headers=h).status_code==400
    assert not list((path/'data/uploads').iterdir())
    assert c.put('/api/check',json={'topic':'resources','task':'aima','done':True,'revision':0},headers=h).status_code==200
    assert c.put('/api/check',json={'topic':'resources','task':'evil','done':True,'revision':0},headers=h).status_code==400

def test_auth_rate_limit(portal):
    app,c,h,path,pw=portal
    anon=app.test_client();tok=anon.get('/api/session').json['csrf']
    for _ in range(9):assert anon.post('/api/login',json={'password':'wrong'},headers={'X-CSRF-Token':tok}).status_code==401
    assert anon.post('/api/login',json={'password':'wrong'},headers={'X-CSRF-Token':tok}).status_code==429
