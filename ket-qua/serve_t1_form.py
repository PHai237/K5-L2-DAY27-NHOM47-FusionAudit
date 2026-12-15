"""Serve only the text T1 form on loopback. Never serves dataset or CVAT images."""
import datetime
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ('reviewer', 'parked', 'moving', 'cam01', 'cam03', 'cam05')


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass  # Do not log personal observation text.

    def reply(self, code, payload, content_type):
        self.send_response(code)
        self.send_header('Content-Type', content_type)
        self.send_header('Content-Length', str(len(payload)))
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        self.wfile.write(payload)

    def do_GET(self):
        if self.path != '/':
            return self.reply(404, b'Not found', 'text/plain')
        self.reply(200, (ROOT/'ket-qua/t1_observation_form.html').read_bytes(), 'text/html; charset=utf-8')

    def do_POST(self):
        origin = f'http://127.0.0.1:{self.server.server_port}'
        if self.path != '/observation' or self.headers.get('Origin') != origin:
            return self.reply(403, b'Forbidden', 'text/plain')
        try:
            size = int(self.headers.get('Content-Length', '0'))
            if not 0 < size <= 32768:
                raise ValueError('size')
            doc = json.loads(self.rfile.read(size))
            if (doc.get('schema'), doc.get('task_id'), doc.get('job_id'), doc.get('frame')) != ('NHOM47-T1-v1', 114, 103, 0):
                raise ValueError('scope')
            if doc.get('source') != 'human_entered_local_form' or doc.get('direct_observation_confirmed') is not True:
                raise ValueError('confirmation')
            if not all(isinstance(doc.get(key), str) and 0 < len(doc[key].strip()) <= 4000 for key in FIELDS):
                raise ValueError('fields')
            if doc['reviewer'] not in ('P1','P2','P3','P4') or doc['parked'].strip() == doc['moving'].strip():
                raise ValueError('reviewer or tracks')
            allowed = ('schema','recorded_at','source','task_id','job_id','frame',*FIELDS,'direct_observation_confirmed')
            saved = {key: doc[key] for key in allowed if key in doc}
            saved['saved_at'] = datetime.datetime.now().astimezone().isoformat(timespec='seconds')
            target = ROOT/'local/t1_human_observation.json'
            target.parent.mkdir(exist_ok=True)
            temp = target.with_suffix('.tmp')
            temp.write_text(json.dumps(saved,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
            temp.replace(target)
        except (ValueError, TypeError, KeyError, json.JSONDecodeError):
            return self.reply(400, b'Invalid observation form', 'text/plain')
        self.reply(200, b'{"saved":true}', 'application/json')


if __name__ == '__main__':
    server = HTTPServer(('127.0.0.1', 8277), Handler)
    print('T1 form ready: http://127.0.0.1:8277/ (no dataset/media routes)', flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
