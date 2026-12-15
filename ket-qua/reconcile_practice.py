"""Reproduce numeric discrepancies using practice JSON only, without changing flags."""
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path
import csv
import hashlib
import json
import math
import sys

import numpy as np
import yaml

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'ket-qua'
sys.path.insert(0, str(ROOT / 'scripts'))
from day27_geometry import cuboid_corners
from fusion_checks_l2 import load_context


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    # Explicit whitelist: no directory discovery, PCD, image, ZIP or holdout access.
    inputs = [OUT / 'thresholds.yaml']
    for seq in ('01', '03', '04'):
        inputs.extend(ROOT / f'data/sequence_{seq}' / name for name in
                      ('labels.json', 'calib_log.json', 'detections_2d.json'))
    inputs.extend(OUT / f'{name}_{seq}.csv' for seq in ('01', '02', '03', '04')
                  for name in ('track_health', 'flags'))
    inputs.extend([OUT / 'audit_log.csv', OUT / 'qc6.csv'])
    before = {str(p.relative_to(ROOT)): digest(p) for p in inputs}
    thresholds = yaml.safe_load((OUT / 'thresholds.yaml').read_text(encoding='utf-8'))
    contexts = {seq: load_context(ROOT / f'data/sequence_{seq}', thresholds)
                for seq in ('01', '03', '04')}
    rows = []

    def metric(case, seq, track, frames, name, value, unit, scope, cam=''):
        rows.append(dict(case=case, seq=f'sequence_{seq}', track_id=track, frames=frames,
                         cam=cam, metric=name, value=float(value), unit=unit, scope=scope))

    ctx = contexts['03']
    lookup = {tid: {r['frame']: r for r in track} for tid, track in ctx['tracks'].items()}
    a, b = lookup[2][5], lookup[2][6]
    jump = abs((b['yaw'] - a['yaw'] + math.pi) % (2 * math.pi) - math.pi)
    metric('yaw_symmetry', '03', 2, '5->6', 'wrapped_yaw_jump', math.degrees(jump), 'deg', 'label_field')
    original = cuboid_corners(b)
    reversed_box = cuboid_corners({**b, 'yaw': b['yaw'] + math.pi})
    distances = np.linalg.norm(original[:, None, :] - reversed_box[None, :, :], axis=2)
    error = max(distances.min(axis=0).max(), distances.min(axis=1).max())
    metric('yaw_symmetry', '03', 2, '6', 'same_box_yaw_plus_pi_corner_set_error', error, 'm',
           'same_pose_symmetry_experiment_not_frame5_vs6_motion')
    for tid, other in ((4, 6), (6, 4)):
        a, b, cross = lookup[tid][11], lookup[tid][12], lookup[other][12]
        dt = b['t'] - a['t']
        assert dt > 0
        same_distance = math.hypot(b['x'] - a['x'], b['y'] - a['y'])
        cross_distance = math.hypot(cross['x'] - a['x'], cross['y'] - a['y'])
        metric('label_continuity', '03', tid, '11->12', 'timestamp_delta', dt, 's', 'label_metadata')
        metric('label_continuity', '03', tid, '11->12', 'same_id_distance_xy', same_distance, 'm', 'label_metadata')
        metric('label_continuity', '03', tid, '11->12', 'same_id_speed_xy', same_distance / dt, 'm/s', 'original_speed_formula')
        metric('label_continuity', '03', tid, '11->12', 'other_id_distance_xy', cross_distance, 'm',
               f'nearest_pair_hypothesis_to_track{other}_not_observed_identity')
        metric('label_continuity', '03', tid, '11->12', 'other_id_distance_over_same_dt', cross_distance / dt,
               'm/s', 'hypothetical_cross_association_not_ground_truth')

    for seq, cam, frames, tracks in (('01', 'cam03', (7, 8), (2, 8)),
                                    ('03', 'cam05', (0, 10), (1, 8))):
        context = contexts[seq]
        for frame in frames:
            observed = [r for r in context['residuals'] if r['cam'] == cam and r['frame'] == frame]
            for tid in tracks:
                values = [r['px'] for r in observed if r['track_id'] == tid]
                if values:
                    metric('projection_proxy', seq, tid, str(frame), 'nearest_detection_residual', values[0], 'px',
                           'JSON_detection_proxy_not_UI_pixel_measurement', cam)
            for group in (False, True):
                values = [r['px'] for r in observed if r['moving'] == group]
                if values:
                    metric('projection_proxy', seq, '', str(frame),
                           'moving_group_median' if group else 'slow_group_median', np.median(values), 'px',
                           'group_from_label_median_speed', cam)

    length = [r['l'] for r in contexts['04']['tracks'][5]]
    metric('confirmed_length', '04', 5, '0-19', 'length_min', min(length), 'm', 'label_metadata_human_sample_frame0')
    metric('confirmed_length', '04', 5, '0-19', 'length_max', max(length), 'm', 'label_metadata_human_sample_frame0')
    assert max(length) == min(length)
    after = {str(p.relative_to(ROOT)): digest(p) for p in inputs}
    assert before == after, 'Inputs must remain unchanged'
    with (OUT / 'practice_reconciliation.csv').open('w', encoding='utf-8', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader(); writer.writerows(rows)
    record = dict(recorded_at=datetime.now(timezone(timedelta(hours=7))).isoformat(timespec='seconds'),
                  source='original_practice_JSON_and_original_geometry_functions',
                  input_sha256=before, numeric_rows=len(rows), cases=dict(Counter(r['case'] for r in rows)),
                  source_code_changed=False, flags_changed=False, thresholds_changed=False,
                  images_requested=0, point_cloud_files_read=0, holdout_accessed=False,
                  CVAT_or_Docker_changes=False, limitations=[
                      'A pi yaw change preserves an unmarked cuboid corner set; appearance alone can hide heading changes.',
                      'Cross association is a pairwise hypothesis, not gold identity or a human observation.',
                      'Residuals compare projected labels with simulated JSON detections, not pixels measured from images.',
                      'Negative sample findings are preserved; no correct=yes/no or root cause is inferred here.'])
    (OUT / 'practice_reconciliation_receipt.json').write_text(
        json.dumps(record, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    for row in rows:
        if row['case'] in ('yaw_symmetry', 'label_continuity'):
            print(f"{row['case']} track{row['track_id']} {row['metric']}: {row['value']:.9f} {row['unit']}")
    print(f'{len(rows)} numeric rows; original inputs unchanged; no images, holdout or infrastructure changes.')


if __name__ == '__main__':
    main()
