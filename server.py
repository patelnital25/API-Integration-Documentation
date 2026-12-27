import io, json, secrets, time, wave
from pathlib import Path
from urllib.parse import urlsplit, parse_qs
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ROOT = Path(__file__).resolve().parent
calls = json.loads((ROOT/'calls.json').read_text())
audio, transcripts, tokens = {}, {}, {}
for call in calls:
    key = call['id']
    lines = call.pop('lines')
    offset = 0
    turns = []
    if call['recordingAvailable']:
        buf = io.BytesIO()
        with wave.open(buf,'wb') as out:
            for i in range(2):
                with wave.open(str(ROOT/f'{key}-{i}.wav'),'rb') as part:
                    if not i:
                        out.setparams(part.getparams())
                        offset = round(part.getnframes()/part.getframerate(),2)
                    out.writeframes(part.readframes(part.getnframes()))
        audio[key] = buf.getvalue()
    transcripts[key] = dict(id=key, turns=[
        dict(speaker='customer',startSeconds=0,text=lines[0]),
        dict(speaker='agent',startSeconds=offset or 3,text=lines[1])])

assets = {'/docs':('index.html','text/html'), '/openapi.json':('openapi.json','application/json'),
          '/ui.js':('package/swagger-ui-bundle.js','application/javascript'),
          '/ui.css':('package/swagger-ui.css','text/css')}

class API(BaseHTTPRequestHandler):
    def log_request(self, *args): pass

    def reply(self, status, data, mime='application/json'):
        if not isinstance(data,bytes):
            data = json.dumps(data).encode()
        self.send_response(status)
        self.send_header('Content-Type',mime)
        self.send_header('Content-Length',str(len(data)))
        self.send_header('Cache-Control','no-store')
        if status == 429: self.send_header('Retry-After','5')
        if status == 401: self.send_header('WWW-Authenticate','Bearer')
        if mime == 'audio/wav': self.send_header('Content-Disposition','attachment; filename="call.wav"')
        self.end_headers()
        self.wfile.write(data)

    def error(self,status,message):
        self.reply(status,dict(error=message))

    def do_POST(self):
        if self.path != '/oauth/token': return self.error(404,'Unknown route')
        if self.headers.get_content_type() != 'application/x-www-form-urlencoded':
            return self.error(400,'Send form fields')
        try:
            size = int(self.headers.get('Content-Length',0))
            if not 0 < size <= 4096: raise ValueError
            fields = parse_qs(self.rfile.read(size).decode(),strict_parsing=True)
        except ValueError:
            return self.error(400,'Invalid form')
        if fields.get('grant_type') != ['client_credentials']:
            return self.error(400,'Expected client_credentials')
        client = fields.get('client_id',[''])[0]
        if client not in ('analytics','reader') or fields.get('client_secret') != ['demo-only']:
            return self.error(401,'Invalid client')
        token = secrets.token_urlsafe(24)
        tokens[token] = (time.monotonic()+900,client)
        self.reply(200,dict(access_token=token,token_type='Bearer',expires_in=900,
                            scope='interactions.read'+(' media.read' if client=='analytics' else '')))

    def do_GET(self):
        url = urlsplit(self.path)
        path = url.path.rstrip('/') or '/docs'
        if path in assets:
            file,mime = assets[path]
            return self.reply(200,(ROOT/file).read_bytes(),mime)
        auth = self.headers.get('Authorization','').split()
        if len(auth)!=2 or auth[0].lower()!='bearer': return self.error(401,'Bearer token required')
        expiry,client = tokens.get(auth[1],(0,None))
        if expiry <= time.monotonic(): return self.error(401,'Invalid or expired token')
        query = parse_qs(url.query,keep_blank_values=True)
        if path == '/interactions':
            if any(k not in ('queue','limit','cursor','simulate') or len(v)!=1 for k,v in query.items()):
                return self.error(400,'Unknown or repeated filter')
            q = {k:v[0] for k,v in query.items()}
            if 'simulate' in q:
                if q['simulate']=='429': return self.error(429,'Slow down')
                if q['simulate']=='500': return self.error(500,'Simulated service failure')
                return self.error(400,'Use 429 or 500')
            if 'queue' in q and q['queue'] not in ('billing','returns','delivery'):
                return self.error(400,'Unknown queue')
            rows = [r for r in calls if 'queue' not in q or r['queue']==q['queue']]
            if q.get('limit','2') not in list('12345'): return self.error(400,'Limit must be 1 to 5')
            limit = int(q.get('limit',2))
            ids = [r['id'] for r in rows]
            if 'cursor' in q and q['cursor'] not in ids: return self.error(400,'Invalid cursor')
            start = ids.index(q['cursor'])+1 if 'cursor' in q else 0
            page = rows[start:start+limit]
            return self.reply(200,dict(items=page,nextCursor=page[-1]['id'] if start+limit<len(rows) else None))
        parts = path.split('/')
        if len(parts) in (3,4) and parts[1]=='interactions':
            key = parts[2]
            row = next((r for r in calls if r['id']==key),None)
            if not row: return self.error(404,'Unknown interaction')
            if len(parts)==3: return self.reply(200,row)
            if client!='analytics': return self.error(403,'media.read required')
            if parts[3]=='recording' and key in audio: return self.reply(200,audio[key],'audio/wav')
            if parts[3]=='transcript':
                if row['transcriptStatus']!='ready': return self.error(409,'Transcript processing')
                return self.reply(200,transcripts[key])
        self.error(404,'Resource unavailable')

if __name__=='__main__':
    server = ThreadingHTTPServer(('127.0.0.1',8765),API)
    print('ConnectHub | http://127.0.0.1:8765/docs | Ctrl+C to stop',flush=True)
    try: server.serve_forever()
    except KeyboardInterrupt: server.server_close()
