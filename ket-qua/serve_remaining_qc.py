"""Loopback-only text form for the remaining practice03/04 reviews; serves no media."""
from datetime import datetime, timezone, timedelta
from http.server import BaseHTTPRequestHandler, HTTPServer
import csv
import json
from pathlib import Path
import secrets

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'ket-qua'
PORT=8278
INSTRUCTIONS={
 'moving_only':'So ảnh cam05 của track1 vàtrack8 ởframe0/10. Viền hộp trùng hay lệch khối màu? Hai nhóm tốc độ thấp/cao là proxy từ nhãn. Không dùng điểm mây ngoài hộp để kết luận sync; không thấy viền thì ghi chưa rõ.',
 'yaw_flip':'So track2 trước/sau frame5/6: chỉ báo hướng nhãn có đảo không, cụm điểm/vật có biểu hiện quay tương ứng không? Khối mô phỏng đối xứng180độ có thể không cho biết đầu–đuôi; thấy nhãn đổi yaw chưa tự chứng minh hướng vật thật sai.',
 'implied_speed':'So cùngtrack_id trước/sau frame11/12. Hộp có nhảy sang cụm điểm khác, track4/6 đổi vị trí hoặc đổi danh tính không? Ghi rõ điểm/vật có chuyển động tương ứng hay chưa rõ; không chỉ chép số84m/s từ cờ.',
 'size_plausible':'Track5 frame0: so hộp với cụm điểm và đối tượng trên cam05 nếu xem ảnh. Nhãn length9,50m là số từ nguồn, không phải bạn đo. Hộp quá dài so điểm, vẫn ôm sát, hay chưa rõ? Chưa tự quy mọi chiều dài lớn thành lỗi.',
 'no_support':'Track90 frame4/11: trong hộp có cụm điểm thuộc vật không? Nếu xem cam01, có vật mô phỏng độc lập với đường viền nhãn không? Nêu che khuất/ngoài FOV/chưa rõ nếu gặp; không tự kết luận ghost chỉ từ số0điểm.'}


def plan():
    with (OUT/'review_plan.csv').open(encoding='utf-8-sig',newline='') as handle:
        views=[row for row in csv.DictReader(handle) if row['seq'] in ('sequence_03','sequence_04') and row['status']=='planned_not_observed']
    tasks={}
    for seq in ('03','04'):
        p=OUT/f'seq{seq}_import_verification.json'
        if not p.exists():continue
        record=json.loads(p.read_text(encoding='utf-8'))
        if (record.get('task_name')!=f'D27-NHOM47-seq{seq}' or not record.get('verification','').startswith('PASS:')
            or type(record.get('task_id')) is not int or not record.get('job_ids')
            or not all(type(job) is int for job in record['job_ids'])):
            continue
        tasks[f'sequence_{seq}']={key:record[key] for key in ('task_id','job_ids')}
    return dict(views=views,tasks=tasks,instructions=INSTRUCTIONS)


class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args):
        pass

    def reply(self,status,payload,kind='application/json; charset=utf-8'):
        self.send_response(status);self.send_header('Content-Type',kind)
        self.send_header('Content-Length',str(len(payload)));self.send_header('Cache-Control','no-store')
        self.end_headers();self.wfile.write(payload)

    def do_GET(self):
        if self.path=='/':return self.reply(200,(OUT/'remaining_qc_form.html').read_bytes(),'text/html; charset=utf-8')
        if self.path=='/plan':return self.reply(200,json.dumps(plan(),ensure_ascii=False).encode('utf-8'))
        return self.reply(404,b'Not found','text/plain')

    def do_POST(self):
        if self.path!='/observations' or self.headers.get('Origin')!=f'http://127.0.0.1:{PORT}':
            return self.reply(403,b'Forbidden','text/plain')
        try:
            size=int(self.headers.get('Content-Length','0'))
            if not 0<size<=65536:raise ValueError('size')
            doc=json.loads(self.rfile.read(size))
            if doc.get('schema')!='NHOM47-remaining-QC-v1' or doc.get('reviewer') not in ('P1','P2','P3','P4') or doc.get('direct_observation_confirmed') is not True:
                raise ValueError('identity/confirmation')
            current=plan();allowed={v['plan_id']:v for v in current['views']}
            observations=doc.get('observations')
            if not isinstance(observations,list) or not 1<=len(observations)<=13:raise ValueError('observations')
            seen=set();saved=[]
            for value in observations:
                item=allowed.get(value.get('plan_id'))
                if not item or item['seq'] not in current['tasks'] or item['plan_id'] in seen:raise ValueError('scope/duplicate')
                mode=value.get('modality');finding=value.get('finding')
                if mode not in ('camera','lidar','both') or not isinstance(finding,str) or not 1<=len(finding.strip())<=4000:
                    raise ValueError('finding')
                seen.add(item['plan_id'])
                saved.append(dict(plan_id=item['plan_id'],seq=item['seq'],frame=int(item['frame']),track_id=item['track_id'],
                    planned_cam=item['cam'],actual_cam=item['cam'] if mode in ('camera','both') else '',
                    modality=mode,finding=finding.strip(),task_id=current['tasks'][item['seq']]['task_id'],
                    job_ids=current['tasks'][item['seq']]['job_ids']))
            payload=dict(schema=doc['schema'],source='human_local_text_form',reviewer=doc['reviewer'],
                direct_observation_confirmed=True,recorded_at=datetime.now(timezone(timedelta(hours=7))).isoformat(timespec='seconds'),
                observations=saved,automatically_applied_to_audit_or_flags=False)
            folder=ROOT/'local/qc_inputs';folder.mkdir(parents=True,exist_ok=True)
            original=folder/(datetime.now(timezone(timedelta(hours=7))).strftime('%Y%m%d-%H%M%S')+'-'+secrets.token_hex(4)+'.json')
            encoded=json.dumps(payload,ensure_ascii=False,indent=2)+'\n'
            original.write_text(encoded,encoding='utf-8')
            pointer=ROOT/'local/remaining_qc_response.json';temporary=pointer.with_suffix('.tmp')
            temporary.write_text(encoded,encoding='utf-8');temporary.replace(pointer)
        except (ValueError,TypeError,KeyError,AttributeError,json.JSONDecodeError):
            return self.reply(400,b'Invalid observation','text/plain')
        return self.reply(200,json.dumps(dict(saved=True,observations=len(saved))).encode('utf-8'))


if __name__=='__main__':
    server=HTTPServer(('127.0.0.1',PORT),Handler)
    print(f'Remaining QC text form: http://127.0.0.1:{PORT}/ ; no media routes or automated annotation changes.',flush=True)
    try:server.serve_forever()
    except KeyboardInterrupt:pass
    finally:server.server_close()
