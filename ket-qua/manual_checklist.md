# Checklist thao tác con người · NHOM47

Codex đã chuẩn bị kỹ thuật tập trung cho cả bốn vai; không cần ba Agent khác. Không có mục nào dưới đây được ghi đã hoàn tất. Quyền AI đã được người dùng xác nhận; các xác nhận học tập/QC còn thiếu.

1. **Môi trường và T1:** báo coach CVAT hiện là 2.83.0, đề cần ≥2.84.0; dùng môi trường được coach chấp nhận, không nâng cấp/đổi/restart hệ thống hiện tại trong phạm vi này. Trên môi trường phù hợp, nạp ZIP và cuboid theo `cvat_import_T1.md`; mở frame0 seq01, xem ba camera, ghi track xe đỗ/xe chạy và ba nhân chứng vào TEAM bằng quan sát thật.
2. **T2:** chạy `team` sau quan sát; nhóm duyệt hoặc sửa `thresholds_proposed.yaml`/`guideline.md`, ghi ai thực sự xác nhận. Khi được xác nhận mới áp dụng vào `thresholds.yaml`, giữ calib_deg=0.5 và kiểm `thresholds`.
3. **T3/QC:** sau T2 đạt, cho chạy bộ luật; người học xác nhận ≥3 cờ/luật hoặc tất cả nếu ít hơn, trong quỹ 30/10/3. Hùng ghi audit thật; cập nhật checked/correct, precision đúng/đã xem, QC và phạm vi quyết định. Không xác nhận các cờ chỉ từ số liệu hoặc Codex.
4. **Khóa và hoàn thiện:** duyệt hồ sơ T1–T3 trước quyền commit/tag/push riêng; chỉ khi lock hợp lệ và coach phát/cho phép mới xử lý holdout đúng một lần. Từng thành viên tự trả lời phần cá nhân, nhóm duyệt báo cáo/5 slide cuối và tự nộp LMS. Không cần trả lời cá nhân ngay trong phiên kỹ thuật này.

## Lệnh kế tiếp đúng trình tự

Các lệnh ghi dưới đây để con người/phiên được phép chạy theo gate. Không phải script chạy một mạch, không chứa lệnh tag/commit/push hoặc chạy holdout.

```powershell
$PyD27 = (Resolve-Path .\.venv\Scripts\python.exe).Path
& $PyD27 check_setup.py --data data --cvat-url http://localhost:8080
if ($LASTEXITCODE -ne 0) { throw 'Dung: moi truong CVAT chua dat' }
# Hiện thất bại vì CVAT2.83.0; chỉ tiếp tục trên môi trường phù hợp do coach chấp nhận.
$CvatUserD27 = Read-Host 'Tai khoan CVAT local'
& $PyD27 scripts/push_cvat_labels.py create --seq data/sequence_01 --zip ../d27-cvat/seq01.zip --group NHOM47 --host http://localhost:8080 --user $CvatUserD27
if ($LASTEXITCODE -ne 0) { throw 'Dung: import seq01 chua thanh cong' }
# Sau khi con người quan sát frame0 và tự điền T1:
& $PyD27 -m labkit --checkpoint team
if ($LASTEXITCODE -ne 0) { throw 'Dung: T1 chua dat' }
# DUNG cho nhom duyet nguong. Chi khi xac nhan ban de xuat dung nguyen thi moi copy:
# Copy-Item ket-qua/thresholds_proposed.yaml ket-qua/thresholds.yaml
& $PyD27 -m labkit --checkpoint thresholds
if ($LASTEXITCODE -ne 0) { throw 'Dung: T2 chua dat' }
# Sau khi thresholds dat va cho phep chuyen T3:
foreach ($s in '01','02','03','04') {
    & $PyD27 scripts/fusion_checks_l2.py --seq "data/sequence_$s" --thresholds ket-qua/thresholds.yaml --out "ket-qua/flags_$s.csv"
    if ($LASTEXITCODE -ne 0) { throw "Fusion checks sequence_$s failed" }
}
# Sau khi co quan sat that, audit va check_report hoan thien:
& $PyD27 -m labkit --checkpoint flags
```

Các ZIP seq02–04 đã có sẵn nếu cần nạp các task còn lại, dùng cùng `create` với sequence/ZIP tương ứng và tên tự động `D27-NHOM47-seq02..04`. Không nạp dữ liệu vào task Day26 hoặc Build Phase. Chưa có xác nhận task mới nào đã được tạo.
