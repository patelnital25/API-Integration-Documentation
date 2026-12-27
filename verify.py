import json, sys, wave, io
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from urllib.parse import urlencode
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)

def read(path,code=200,token='',fields=None):
    req=Request('http://127.0.0.1:8765'+path, urlencode(fields).encode() if fields else None)
    if token: req.add_header('Authorization','Bearer '+token)
    try: r=urlopen(req,timeout=4)
    except HTTPError as e: r=e
    data=r.read()
    assert r.status==code,(path,r.status)
    if code==429: assert r.headers['Retry-After']=='5'
    return json.loads(data) if r.headers.get_content_type()=='application/json' else data

assert b'SwaggerUIBundle' in read('/docs')
assert len(read('/ui.js'))>100000 and read('/ui.css')
spec=read('/openapi.json')
assert len(spec['paths'])==5
collection=json.loads(Path('ConnectHub.postman_collection.json').read_text())
env=json.loads(Path('Local.postman_environment.json').read_text())
values={v['key']:v['value'] for v in env['values']}
def expand(value):
    for k,v in values.items(): value=value.replace('{{'+k+'}}',v)
    return value
for item in collection['item']:
    req=item['request']
    path=expand(req['url']['raw']).removeprefix(values['baseUrl'])
    if req['method']=='POST':
        form={f['key']:expand(f['value']) for f in req['body']['urlencoded']}
        t=read(path,fields=form)['access_token']
    else:
        result=read(path,token=t)
        if path.endswith('recording'):
            with wave.open(io.BytesIO(result)) as w: assert w.getnframes()>50000
        if path.endswith('transcript'): assert len(result['turns'])==2
        if path.endswith('105'): assert result['id']=='int-105'
root='/interactions'
read(root,401)
read('/oauth/token',401,fields=dict(form,client_secret='wrong'))
reader=read('/oauth/token',fields=dict(form,client_id='reader'))['access_token']
read(root,token=reader)
read(root+'/int-105/recording',403,reader)
read(root+'/int-102/recording',404,t)
read(root+'/int-104/transcript',409,t)
read(root+'/missing',404,t)
for q,c in [('limit=0',400),('simulate=429',429),('simulate=500',500)]:
    read(root+'?'+q,c,t)
first=read(root+'?queue=billing',token=t)
second=read(root+'?queue=billing&cursor='+first['nextCursor'],token=t)
assert [x['id'] for x in first['items']+second['items']]==['int-105','int-103','int-101']
assert second['nextCursor'] is None
assert set(first['items'][0])==set(spec['components']['schemas']['Interaction']['required'])
print('PASS | Swagger assets, five collection routes, WAV, transcript, paging, scopes and errors')
