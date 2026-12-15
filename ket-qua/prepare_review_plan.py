"""Prepare a practice-only review plan from numeric metadata; never record observations."""
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import sys

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from fusion_checks_l2 import load_context  # noqa: E402
from day27_geometry import project_box, velo_to_cam  # noqa: E402

PRACTICE = ('01', '02', '03', '04')
OUT = ROOT / 'ket-qua'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    with (OUT / 'audit_log.csv').open(encoding='utf-8-sig', newline='') as handle:
        if list(csv.DictReader(handle)):
            print('STOP: preserve the active review plan and actual audit; no outputs changed.')
            return 2
    protected = [OUT / n for n in ('thresholds.yaml', 'audit_log.csv', 'qc6.csv')]
    for seq in PRACTICE:
        protected += [OUT / f'flags_{seq}.csv', OUT / f'track_health_{seq}.csv']
        protected += [ROOT / 'data' / f'sequence_{seq}' / n
                      for n in ('labels.json', 'calib_log.json', 'detections_2d.json')]
    before = {str(p.relative_to(ROOT)): digest(p) for p in protected}
    thresholds = yaml.safe_load((OUT / 'thresholds.yaml').read_text(encoding='utf-8'))
    contexts = {f'sequence_{s}': load_context(ROOT / 'data' / f'sequence_{s}', thresholds)
                for s in PRACTICE}
    rows = []
    issues = []
    summary = []

    def area(ctx, track, frame, cam):
        obj = next((r for r in ctx['tracks'][track] if r['frame'] == frame), None)
        if obj is None:
            return 0.0
        calib = ctx['calib']
        size = calib['image_size']
        box = project_box(obj, calib['intrinsic'][cam],
                          velo_to_cam(calib['cam_to_velo_by_frame'][cam][frame]), size)
        if box is None:
            return 0.0
        # Clipped projected area is a geometry proxy, not a visual observation.
        return max(0, min(size[0], box[2]) - max(0, box[0])) * max(0, min(size[1], box[3]) - max(0, box[1]))

    def append(flag_id, seq, track, frame, cam, rule, source_line, purpose):
        key = (seq, frame, track, cam)
        existing = next((r for r in rows if (r['seq'], r['frame'], r['track_id'], r['cam']) == key), None)
        if existing:
            existing['flag_ids'] += ';' + flag_id
            return
        score = area(contexts[seq], track, frame, cam) if cam else 0
        rows.append(dict(plan_id=f'V{len(rows)+1:02d}', flag_ids=flag_id, seq=seq,
                         frame=frame, track_id=track, cam=cam, rule=rule,
                         source_flag_line=source_line, reason=purpose,
                         projected_area_px2=round(score, 2),
                         FOV_basis='numeric_projection_only' if score else 'needs_camera_selection',
                         responsible='Hạ', status='planned_not_observed'))

    for s in PRACTICE:
        seq = f'sequence_{s}'
        ctx = contexts[seq]
        cams = sorted(ctx['calib']['intrinsic'])
        with (OUT / f'flags_{s}.csv').open(encoding='utf-8-sig', newline='') as handle:
            flags = list(csv.DictReader(handle))
        for idx, flag in enumerate(flags, 2):
            fid = f'{s}-L{idx}'
            rule = flag['rule']
            start, end = int(flag['frame_from']), int(flag['frame_to'])
            frames = {
                'calib_step': [max(0, start-1), start],
                'moving_only': [start, min(19, end+1)],
                'size_drift': [max(0, start-1), start],
                'yaw_flip': [max(0, start-1), start],
                'implied_speed': [start, end],
                'size_plausible': [start],
                'no_support': [start, end],
            }[rule]
            summary.append((fid, seq, rule, flag['track_id'] or 'camera', frames))
            if not flag['track_id']:
                cam = flag['cam']
                excluded = {3} if s == '01' else {2, 4, 6}
                for moving in (False, True):
                    candidates = [tid for tid, speed in ctx['speeds'].items()
                                  if tid not in excluded
                                  and (speed > thresholds['moving_speed_ms']) == moving
                                  and all(area(ctx, tid, fr, cam) > 0 for fr in frames)]
                    if not candidates:
                        issues.append(f'{fid}: no common-FOV speed-proxy track for moving={moving}')
                        continue
                    track = max(candidates, key=lambda tid: min(area(ctx, tid, fr, cam) for fr in frames))
                    for fr in frames:
                        append(fid, seq, track, fr, cam, rule, idx,
                               f'{rule}: so cùng camera trước/sau; nhóm tốc độ từ nhãn, chưa xác nhận xe đỗ/chạy')
            else:
                track = int(flag['track_id'])
                common = [cam for cam in cams if all(area(ctx, track, fr, cam) > 0 for fr in frames)]
                common_cam = max(common, key=lambda cam: min(area(ctx, track, fr, cam) for fr in frames)) if common else None
                for fr in frames:
                    cam = common_cam or max(cams, key=lambda c: area(ctx, track, fr, c))
                    if area(ctx, track, fr, cam) <= 0:
                        cam = ''
                        issues.append(f'{fid}: track{track}/frame{fr} no projected FOV')
                    append(fid, seq, track, fr, cam, rule, idx,
                           f'{rule}: kiểm đối tượng/điểm/box và liên tục track; không suy kết luận từ số đo')

    per_seq = Counter(r['seq'] for r in rows)
    per_track = Counter((r['seq'], r['track_id']) for r in rows)
    assert len(rows) <= 30 and max(per_seq.values(), default=0) <= 10 and max(per_track.values(), default=0) <= 3
    with (OUT / 'review_plan.csv').open('w', encoding='utf-8', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader(); writer.writerows(rows)
    table = '\n'.join(f'| {fid} | {seq[-2:]} | {rule} | {track} | {", ".join(map(str, frames))} |'
                      for fid, seq, rule, track, frames in summary)
    doc = f'''# Kế hoạch kiểm cờ · Hạ phụ trách

Phối hợp: Hải mở đúng task/track; Dương đối chiếu guideline; Hùng ghi audit thực tế. Đây là kế hoạch dựa trên metadata, chưa có lượt xem hoặc kết luận đúng/sai.

| Cờ (sequence-dòng CSV) | Seq | Luật | Track | Frame đề nghị |
| --- | --- | --- | --- | --- |
{table}

review_plan.csv có{len(rows)}lượt dự kiến, theo sequence: {dict(per_seq)}; tối đa{max(per_track.values())}lượt/track. Quỹ còn lại lý thuyết toàn nhóm:{30-len(rows)}; phải tính lại sau khi có audit thực tế. Camera chọn bằng diện tích hộp chiếu từ geometry gốc; chưa chứng minh thấy rõ vật/đúng danh tính. Các track của cờ camera được chọn theo nhóm tốc độ suy từ nhãn, chưa thay xác nhận xe đỗ/chạy.

Kiểm trạng thái T1 và checkpoint team/thresholds trước khi thực hiện; dùng biên nhận hiện tại để tránh làm lại bước đã xong. Seq01 đã có task114/job103. Seq03/04 chưa xác minh task; chuẩn bị import bằng hướng dẫn cvat_import_T1.md khi đến bước đó. Không mở sequence05.

Mỗi lần xem thật ghi seq,frame,track_id,cam,reviewer,reason,finding vào audit_log.csv. Chỉ sau khi có bằng chứng mới điền checked=yes và correct=yes/no ở dòng cờ tương ứng. Xem lại cùng ảnh không tốn thêm; kế hoạch này vẫn đếm bảo thủ từng track×frame×camera. Nếu không đủ căn cứ từ các frame đề nghị, giữ chưa xác nhận và điều chỉnh kế hoạch trong quỹ trước khi xem thêm. Không tự suy một cờ đúng hoặc sai để đủ slide.

Các luật hiện có dưới3cờ/luật, nên cần xem toàn bộ8cờ. Seq02 có0cờ vẫn cần thảo luận ngưỡng có quá lỏng không, chưa được gọi sạch. Nếu chỉ thấy khối mô phỏng, không khẳng định hướng đầu–đuôi từ chi tiết không tồn tại.

Vấn đề chọn camera còn lại: {issues or 'Không có theo phép chiếu metadata; vẫn cần kiểm trên CVAT.'}
'''
    (OUT / 'review_plan.md').write_text(doc, encoding='utf-8', newline='\n')
    after = {str(p.relative_to(ROOT)): digest(p) for p in protected}
    assert before == after, 'Protected inputs changed'
    receipt = dict(planned_views=len(rows), per_sequence=dict(per_seq),
                   max_views_per_track=max(per_track.values()), flag_rows_covered=len(summary),
                   manual_selection_issues=issues, original_inputs_unchanged=True,
                   observations_created=0, images_read=0, holdout_accessed=False,
                   input_sha256=before)
    (ROOT / 'local/review_plan_receipt.json').write_text(json.dumps(receipt, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print(json.dumps({k:v for k,v in receipt.items() if k != 'input_sha256'}, ensure_ascii=False))


if __name__ == '__main__':
    raise SystemExit(main())
