# Checklist thao tác con người · NHOM47

> **Seq01 đã nạp và kiểm số liệu:** task114/job103, 20 frame/60 ảnh camera/10 track/200 cuboid, đối chiếu nguồn đạt. Không chạy lại import. Mở http://localhost:8080/tasks/114/jobs/103?frame=0, tự quan sát và điền T1, rồi tiếp tục từ checkpoint team. [Biên nhận](seq01_import_verification.json).

**Phiếu đã chuẩn bị để bạn làm:** phiên hiện tại chạy tại http://127.0.0.1:8277/; mở lại máy chủ bằng `.\.venv\Scripts\python.exe ket-qua/serve_t1_form.py` nếu cần. Bấm liên kết CVAT trong phiếu và làm theo hướng dẫn chọn ba camera. Điền ID xe đỗ/xe chạy và nhận xét riêng từng camera; bấm Lưu rồi báo Codex đã lưu. Bản HTTP lưu chữ vào `local/t1_human_observation.json`; nếu mở [file HTML trực tiếp](t1_observation_form.html), JSON tải xuống Downloads. Không gửi ảnh hoặc mật khẩu. Lệnh tự mở trình duyệt của agent bị công cụ chặn; chưa có bằng chứng các khung camera đã được bố trí hoặc người học đã quan sát.

Gói practice được `scripts/build_cvat_task.py` gọi là synthetic kit. Quan sát hình xe mô phỏng cùng LiDAR/cuboid; không dùng ảnh PandaSet minh họa README hoặc dữ liệu ngoài để thay thế.

Sau khi ghi nhận thật được đưa vào TEAM, dùng `.\.venv\Scripts\python.exe ket-qua/run_practice_after_t1.py`. Công cụ chạy setup/team/thresholds gốc trước, rồi mới chạy flags 01–04 và xuất t3_flag_counts.csv. Nếu T1 còn thiếu, kết quả hiện tại trong [practice_resume_status.json](practice_resume_status.json) ghi rõ dừng ở team. Công cụ không ghi đè flags đã có, không điền checked/correct, không mở ảnh, không tự tạo Git/tag hoặc chạy holdout.

Cập nhật 15/12/2026: CVAT đã nâng có backup/restore-test lên **2.85.0**, check_setup đạt. Dương đã duyệt và áp dụng ngưỡng tại `bc9bb04`; không chép lại hoặc đổi ngưỡng. Chi tiết và giới hạn xác minh: [status_20261215.md](status_20261215.md). Codex chưa mở ảnh dữ liệu, chưa điền quan sát hoặc câu trả lời cá nhân.

1. Đăng nhập `http://localhost:8080`, Ctrl+F5 để lấy UI mới; tự kiểm một job cũ vẫn mở được, không sửa nhãn. Seq01 đã nạp; mở đúng task114/job103, không chạy lại lệnh tạo task và không chọn task Day26/Build Phase. ZIP seq01 có sẵn tại `C:\My Future\d27-cvat\seq01.zip`; không upload trực tiếp labels.json qua UI.
2. Mở `D27-NHOM47-seq01`, frame0, cam01/cam03/cam05; tự ghi track xe đỗ, track xe chạy và ảnh/điểm LiDAR/cuboid có đồng ý không vào TEAM. Lượt khởi động này miễn quỹ theo sổ lệnh; không tự suy từ bảng số.
3. Sau team/thresholds đạt mới chạy T3. Xác nhận ≥3 cờ/luật hoặc tất cả nếu ít hơn. Ghi audit thật với track_id/reason/finding/reviewer P1–P4; quỹ 30 toàn nhóm, 10/sequence, 3/track. Sau đó cập nhật checked/correct, precision đúng/đã xem, QC và điều kiện Hold/Rework.
4. Nhóm duyệt T1–T3 trước quyền khóa/công bố riêng. Holdout chỉ sau lock hợp lệ và coach cho phép, đúng một lần. Từng người tự hoàn thiện báo cáo/Exit ticket và LMS; nhóm chốt 5 slide cuối. Không cần ba Agent riêng.

## Import bằng công cụ đăng nhập local

Codex đã mở cửa sổ PowerShell trong phiên ngày 15/12 để nhập tài khoản trực tiếp trên máy. Đoạn công cụ dưới được giữ để tham khảo; seq01 hiện đã nạp và có biên nhận DB ở trên. Không cần chạy lại. Chỉ dùng khi có yêu cầu kiểm lại riêng:

```powershell
powershell -NoProfile -File .\ket-qua\import_seq01_local.ps1
```

`import_seq01_local.ps1` kiểm môi trường và SHA-256 ZIP, gọi đúng `scripts/push_cvat_labels.py create` gốc cho seq01, rồi gọi `verify_seq01_import.py` chỉ đọc metadata/nhãn qua API. Mật khẩu nhập ẩn, chỉ tồn tại trong môi trường tiến trình lúc chạy và được dọn ở finally; không ghi ra tệp hoặc Git. Không lấy ảnh, tự điền TEAM, chạy flags, holdout hoặc thao tác Git. Sau khi xác minh thực sự đạt, biên nhận thật nằm ở `local/cvat_seq01_import.json` (bị ignore). Công cụ mới đã qua kiểm cú pháp PowerShell/Python và payload seq01 với SDK; chưa coi đó là import đã thành công.

## Lệnh theo thứ tự, dừng ở từng gate

```powershell
$env:PYTHONUTF8 = '1'
$PyD27 = (Resolve-Path .\.venv\Scripts\python.exe).Path
& $PyD27 check_setup.py --data data --cvat-url http://localhost:8080
if ($LASTEXITCODE -ne 0) { throw 'Dung: moi truong chua dat' }
$CvatUserD27 = Read-Host 'Tai khoan CVAT local cua Hai'
& $PyD27 scripts/push_cvat_labels.py create --seq data/sequence_01 --zip 'C:\My Future\d27-cvat\seq01.zip' --group NHOM47 --host http://localhost:8080 --user $CvatUserD27
if ($LASTEXITCODE -ne 0) { throw 'Dung: import seq01 chua thanh cong' }
# DUNG: con nguoi quan sat frame0 va tu dien muc T1 trong TEAM.
& $PyD27 -m labkit --checkpoint team
if ($LASTEXITCODE -ne 0) { throw 'Dung: T1 chua dat' }
& $PyD27 -m labkit --checkpoint thresholds
if ($LASTEXITCODE -ne 0) { throw 'Dung: T2 chua dat' }
# Chi tiep tuc T3 khi hai checkpoint tren dat.
foreach ($s in '01','02','03','04') {
    & $PyD27 scripts/fusion_checks_l2.py --seq "data/sequence_$s" --thresholds ket-qua/thresholds.yaml --out "ket-qua/flags_$s.csv"
    if ($LASTEXITCODE -ne 0) { throw "Fusion checks sequence_$s failed" }
}
# DUNG: quan sat co that, audit, checked/correct va check_report.
& $PyD27 -m labkit --checkpoint flags
```

Nhập mật khẩu tại prompt; không lưu vào tệp hoặc gửi AI. Nếu script phát hiện task cùng tên/đã có nhãn, tự đối chiếu task ID và sequence theo [cvat_import_T1.md](cvat_import_T1.md), không tạo trùng/xóa nhãn để chạy lại. Seq02–04 đã có ZIP, chỉ nạp đúng sequence cần kiểm. Không có lệnh tự động commit, push, tag hoặc holdout trong checklist này.
