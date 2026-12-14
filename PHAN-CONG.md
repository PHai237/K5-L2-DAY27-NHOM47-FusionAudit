# Phân công NHOM47 · Day 27

Lead: **Phạm Văn Dương (P3)**. Nhánh **A** (chỉ chỉnh ngưỡng, không sửa luật). Lệnh chi tiết: [ngay-27/lab-27.md](ngay-27/lab-27.md). Mốc giờ: [CHECKPOINTS.md](CHECKPOINTS.md).

## Đã xong (lead)

- [x] Fork công khai đúng mẫu tên `K5-L2-DAY27-NHOM47-FusionAudit` (Hải fork).
- [x] Điền `TEAM.md`: mã nhóm, level, nhánh, bảng Họ tên + MSSV + GitHub + bí danh + vai + máy CVAT.
- [x] Tạo sẵn 4 báo cáo cá nhân `report/team/<MSSV>_<HoTen>.md` (đã điền họ tên, MSSV, vai).
- [x] Chia sequence 01–04 cho 4 máy CVAT; P3 là người duy nhất ghi `audit_log.csv`.

## Việc cần làm ngay (trước buổi)

| Ai | Việc |
| --- | --- |
| Hải (P1) | Repo → Settings → Collaborators → mời `hung-1503` và `hanguyen1406` (chỉ chủ repo mời được). |
| Hùng, Hạ | Chấp nhận lời mời, rồi `git clone https://github.com/PHai237/K5-L2-DAY27-NHOM47-FusionAudit.git`. |
| Cả 4 | `python -m pip install -r requirements.txt` và `python check_setup.py`. CVAT local ≥ 2.84.0 tại `http://localhost:8080` (cũ hơn thì `bash scripts/upgrade_cvat.sh <thư-mục-cvat>`). |
| Cả 4 | Nhận `day27_practice.zip` từ coach, giải nén vào `data/` (không commit). Chạy `python check_setup.py --data data --cvat-url http://localhost:8080`. |
| Cả 4 | Đóng gói và đẩy task CVAT cho **sequence của máy mình** (bảng dưới), zip ghi ra `../d27-cvat/`, nhóm `--group NHOM47`. |

| Máy | Người | Sequence |
| --- | --- | --- |
| 1 | Hải (P1) | `sequence_01` |
| 2 | Hùng (P2) | `sequence_02` (+ `sequence_05` hold-out ở T4) |
| 3 | Dương (P3) | `sequence_03` |
| 4 | Hạ (P4) | `sequence_04` |

```sh
python scripts/build_cvat_task.py --seq data/sequence_0N --out ../d27-cvat/seq0N.zip
python scripts/push_cvat_labels.py create --seq data/sequence_0N --zip ../d27-cvat/seq0N.zip --group NHOM47 --host http://localhost:8080 --user <tai-khoan>
```

Mật khẩu CVAT nhập khi script hỏi hoặc qua `CVAT_PASSWORD`. Không ghi mật khẩu vào tệp.

## Việc theo chặng

| Chặng | Phạm Hải · P1 Guideline | Lê Trần Phi Hùng · P2 Chạy lệnh | Phạm Văn Dương · P3 Nhật ký + Điều phối | Nguyễn Nhật Hạ · P4 QC |
| --- | --- | --- | --- | --- |
| **T1** 0–15′ | Mở `D27-NHOM47-seq01` frame 0, điền mục T1 trong `TEAM.md` (xe đỗ, xe chạy, nhân chứng bất đồng). | Kiểm `check_setup.py` trên máy mình. | Bấm giờ. Chạy `python -m labkit --checkpoint team`. | Kiểm `check_setup.py` trên máy mình. |
| **T2** 15–40′ | Đọc phân bố 4 `track_health_0N.csv`, viết `ket-qua/thresholds.yaml`: 6 ngưỡng, mỗi dòng `# lý do:` có con số. **Giữ `calib_deg: 0.5`.** | Chạy `labkit --health` cho 01–04, copy `templates/thresholds.yaml` sang `ket-qua/`. | Bấm giờ, chạy `--checkpoint thresholds`. | Soát mỗi lý do có số cụ thể (vd `38/40 track < 0.02`), không đặt ngưỡng sát trung vị. |
| **T3** 40–80′ | Ghi điều chỉnh ngưỡng khi gặp sequence sạch vào `check_report.md`. | Chạy `fusion_checks_l2.py` cho 01–04 ra `ket-qua/flags_0N.csv`; điền `checked`/`correct` sau mỗi lượt xem. | **Người duy nhất** ghi `ket-qua/audit_log.csv` (đủ `track_id`, `reason`, `finding`). Giữ ≤ 30 lượt, ≤ 3/track, ≤ 10/sequence. | Viết `ket-qua/check_report.md`: precision dạng `đúng/đã xem`, px trung vị xe đỗ vs xe chạy (calib vs đồng bộ), nhắc sequence không có cờ. |
| **Phút 80** | — | Chạy `--checkpoint flags`. | Commit `TEAM.md` + `ket-qua`, `git tag lock-d27`, push nhánh và tag. **Không sửa ngưỡng sau đó.** | — |
| **T4** 80–95′ | — | Giải nén `day27_holdout_seq05.zip`, chạy `fusion_checks_l2.py` **đúng một lần** ra `ket-qua/flags_holdout.csv`, `--checkpoint holdout`. | Ghi lượt mở ảnh seq05 (từ quỹ còn lại). | — |
| **T5** 95–135′ | Hỗ trợ QC gán nguyên nhân gốc cho lỗi ngưỡng/cuboid. | Hỗ trợ đối chiếu cờ với `qc6.csv`. | Viết `report/team/group_report.md`; làm 5 slide `ket-qua/present.pdf`; chạy `--checkpoint submit`, commit, push. | `ket-qua/qc6.csv` (mỗi camera × sequence), `ket-qua/decision.md`: Release / Hold / Rework ở đơn vị nhỏ nhất, mọi Hold/Rework có `condition`. |
| **T6** 135–180′ | Slide 1: ngưỡng và lý do. | Slide 2 + 4: cờ đúng/sai, kết quả seq05. | Dẫn trình bày, giữ 6′. | Slide 3 + 5: calib vs đồng bộ, quyết định. |

## Mọi thành viên

- Điền báo cáo cá nhân của mình trong `report/team/` (thay hết `...`, trả lời 3 câu Exit ticket).
- Tự nộp URL fork công khai lên LMS bằng tài khoản cá nhân trước deadline GMT+7.
- Không commit `data/`, `.zip`, ảnh, ảnh chụp CVAT, mật khẩu.

## Mã nguyên nhân gốc (nhắc nhanh)

calib → `SNS`; đồng bộ → `SNS` hoặc `PRC`; box ma → `LBL` hoặc `MDL`; lỗi cuboid/ID khác → `LBL`.
