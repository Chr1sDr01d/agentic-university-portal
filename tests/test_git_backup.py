import io,json,sqlite3
import pytest
from test_portal import portal
from git_backup import export,restore,TABLES
from server import create_app

def test_git_backup_roundtrip_and_credentials(portal):
    app,c,h,path,pw=portal
    for rev,body in enumerate(['My initial reasoning','Revised notes **with formatting**']):
        assert c.put('/api/notes',headers=h,json={'topic':'S1-W01','body':body,'revision':rev}).status_code==200
    assert c.put('/api/check',headers=h,json={'topic':'S1-W01','task':'lecture','done':True,'revision':0}).status_code==200
    for content in [b'first submitted report',b'revised submitted report']:
        assert c.post('/api/submissions',headers=h,data={'topic':'S1-W01','assistance':'Conceptual assistance','files':(io.BytesIO(content),'report.txt')}).status_code==201
    export(path/'data',path/'backup')
    export(path/'data',path/'again')
    one={str(p.relative_to(path/'backup')):p.read_bytes() for p in (path/'backup').rglob('*') if p.is_file()}
    two={str(p.relative_to(path/'again')):p.read_bytes() for p in (path/'again').rglob('*') if p.is_file()}
    assert one==two
    assert b'password_hash' not in one['records.json'] and b'generation' not in one['records.json']
    assert set(one)=={'records.json','manifest.json','notes/S1-W01.md'}|{'uploads/'+f['id'] for f in c.get('/api/state').json['files']}
    restore(path/'backup',path/'restored')
    with sqlite3.connect(path/'data/portal.sqlite3') as src, sqlite3.connect(path/'restored/portal.sqlite3') as dst:
        for t in TABLES: assert src.execute(f'SELECT * FROM {t} ORDER BY 1,2').fetchall()==dst.execute(f'SELECT * FROM {t} ORDER BY 1,2').fetchall()
        assert not dst.execute("SELECT * FROM meta WHERE key='password_hash'").fetchall()
    restored=create_app(path/'restored').test_client()
    s=restored.get('/api/session').json
    assert s['setup_required']
    assert restored.post('/api/setup',headers={'X-CSRF-Token':s['csrf']},json={'code':(path/'restored/setup.code').read_text(),'password':pw}).status_code==200
    assert restored.get('/api/state').json['notes'][0]['body']=='Revised notes **with formatting**'
    for f in c.get('/api/state').json['files']:
        assert restored.get('/api/files/'+f['id']).data==c.get('/api/files/'+f['id']).data
    with pytest.raises(ValueError):restore(path/'backup',path/'data')
    (path/'backup/records.json').write_text('{}')
    with pytest.raises(ValueError,match='checksum'):restore(path/'backup',path/'bad')
    assert not (path/'bad').exists()
