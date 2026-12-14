"""Measure practice only with original geometry/context; do not call checker rules."""
import csv
import hashlib
import json
import math
from pathlib import Path
import sys

import numpy as np
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from fusion_checks_l2 import load_context, runs  # noqa: E402
from day27_geometry import points_in_box, read_pcd_xyz  # noqa: E402


def digest(path):
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def write(name, rows):
    with (ROOT / "ket-qua" / name).open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def median(values):
    return round(float(np.median(values)), 6) if values else ""


def longest(frames):
    return max((end - start + 1 for start, end in runs(frames)), default=0)


def main():
    protected = [ROOT / "ket-qua" / n for n in ("thresholds.yaml", "audit_log.csv", "track_health_01.csv", "track_health_02.csv", "track_health_03.csv", "track_health_04.csv")]
    before = {str(p.relative_to(ROOT)): digest(p) for p in protected}
    th = yaml.safe_load((ROOT / "scripts/thresholds.yaml").read_text(encoding="utf-8"))
    tracks, camera_frames, summaries = [], [], []
    for n in range(1, 5):
        seq = f"sequence_{n:02d}"
        directory = ROOT / "data" / seq
        ctx = load_context(directory, th)
        clouds = {fr["frame"]: read_pcd_xyz(directory / f"lidar/{fr['frame']:06d}.pcd") for fr in ctx["labels"]}
        for tid, rows in sorted(ctx["tracks"].items()):
            steps = [(a["frame"], b["frame"], math.hypot(b["x"]-a["x"], b["y"]-a["y"])/max(b["t"]-a["t"], 1e-6)) for a,b in zip(rows, rows[1:])]
            peak = max(steps, key=lambda x: x[2], default=("", "", 0))
            ref = {k: float(np.median([r[k] for r in rows[:3]])) for k in ("l", "w", "h")}
            changes = [(r["frame"], max(abs(r[k]-ref[k])/ref[k] for k in ref)) for r in rows]
            size_peak = max(changes, key=lambda x: x[1])
            yaws = [(b["frame"], math.degrees(abs((b["yaw"]-a["yaw"]+math.pi)%(2*math.pi)-math.pi))) for a,b in zip(rows, rows[1:])]
            yaw_peak = max(yaws, key=lambda x: x[1], default=("", 0))
            support = []
            for row in rows:
                cloud = clouds[row["frame"]]
                above_floor = cloud[cloud[:,2] > row["z"] - row["h"]/2 + 0.2]
                support.append((row["frame"], int(points_in_box(above_floor, row))))
            below = [f for f,c in support if c < th["min_points"]]
            tracks.append(dict(seq=seq,track_id=tid,label_frames=len(rows),frame_from=rows[0]["frame"],frame_to=rows[-1]["frame"],median_speed_ms=round(ctx["speeds"][tid],6),max_step_speed_ms=round(peak[2],6),max_speed_frame_from=peak[0],max_speed_frame_to=peak[1],max_size_relative_to_first3=round(size_peak[1],6),max_size_frame=size_peak[0],max_yaw_jump_deg=round(yaw_peak[1],6),max_yaw_frame=yaw_peak[0],min_support_points=min(c for f,c in support),median_support_points=median([c for f,c in support]),support_below_template10_frames=len(below),longest_support_below_template10=longest(below)))
        for cam in ("cam01", "cam03", "cam05"):
            frame_rows = []
            for f in range(20):
                residual = [r for r in ctx["residuals"] if r["cam"]==cam and r["frame"]==f]
                parked = [r["px"] for r in residual if not r["moving"]]
                moving = [r["px"] for r in residual if r["moving"]]
                all_px = [r["px"] for r in residual]
                all_med = median(all_px)
                gap = round(float(np.median(moving)-np.median(parked)),6) if moving and parked else ""
                deg = round(math.degrees(math.atan(float(all_med)/ctx["calib"]["intrinsic"][cam][0][0])),6) if all_med!="" else ""
                row=dict(seq=seq,cam=cam,frame=f,matched_observations=len(residual),parked_proxy_n=len(parked),moving_proxy_n=len(moving),median_residual_px=all_med,parked_proxy_median_px=median(parked),moving_proxy_median_px=median(moving),moving_minus_parked_px=gap,median_residual_deg=deg)
                frame_rows.append(row)
                camera_frames.append(row)
            valid = [r for r in frame_rows if r["median_residual_px"]!=""]
            gaps = [r for r in frame_rows if r["moving_minus_parked_px"]!=""]
            max_deg = max(valid, key=lambda r:r["median_residual_deg"])
            max_gap = max(gaps, key=lambda r:r["moving_minus_parked_px"]) if gaps else None
            summaries.append(dict(seq=seq,cam=cam,valid_residual_frames=len(valid),frames_with_both_proxy_groups=len(gaps),max_median_residual_deg=max_deg["median_residual_deg"],max_deg_frame=max_deg["frame"],max_moving_minus_parked_px=max_gap["moving_minus_parked_px"] if max_gap else "",max_gap_frame=max_gap["frame"] if max_gap else "",longest_deg_above_fixed05=longest([r["frame"] for r in valid if r["median_residual_deg"]>.5]),longest_gap_above_template6=longest([r["frame"] for r in gaps if r["moving_minus_parked_px"]>6])))
    assert len(tracks)==41 and sum(r["label_frames"] for r in tracks)==808
    assert len(camera_frames)==240 and len(summaries)==12
    write("practice_track_evidence.csv",tracks)
    write("practice_camera_frame.csv",camera_frames)
    write("practice_camera_summary.csv",summaries)
    assert before=={str(p.relative_to(ROOT)):digest(p) for p in protected}
    (ROOT/"local").mkdir(exist_ok=True)
    (ROOT/"local/practice_evidence_receipt.json").write_text(json.dumps({"protected_sha256":before,"track_rows":41,"label_instances":808,"camera_frame_rows":240,"camera_summary_rows":12,"methods":"original load_context/residuals/geometry, no rule calls, proxy moving_speed_ms=1 and match_gate_px=120 from template"},indent=2),encoding="utf-8")
    for row in tracks:
        if row["max_step_speed_ms"]>50 or row["max_size_relative_to_first3"]>.1 or row["max_yaw_jump_deg"]>120 or row["longest_support_below_template10"]:
            print(json.dumps(row))
    for row in summaries:
        print(json.dumps(row))


if __name__=="__main__":
    main()
