# Task và cuboid CVAT · Hải phụ trách

> Trạng thái mới: seq03 đã nạp tại task115/job104 (10track/200cuboid); seq04 tại task116/job105 (11track/208cuboid hiển thị và1outside marker). Đã kiểm metadata và toàn bộ payload bằng API, không ghi nhận QC thay người xem. Phiếu kiểm6cờ còn lại: http://127.0.0.1:8278/ . Không cần nạp lại task hoặc nhập lại T1. Cam03/seq01 giữ Hold; metadata lưu trong task114 khớp nguồn, sai khác0.


## Trạng thái hiện tại

Seq01 đã nạp thành công tại task114/job103, tên D27-NHOM47-seq01. Biên nhận seq01_import_verification.json:20frame,60ảnh camera có calibration,10track,200cuboid khớp nguồn. Không chạy lại lệnh create cho seq01. CVAT hiện2.85.0; không nâng cấp/khởi động lại hệ thống.

Mở http://localhost:8080/tasks/114/jobs/103?frame=0, chọn3khung camera qua Layout/Context images; dùng bánh răng chọn cam01.jpg,cam03.jpg,cam05.jpg. Chọn đối tượng, đọc thuộc tính track_id nguồn. Đối chiếu điểm LiDAR,cuboid,hình chiếu; ghi xe đỗ/xe chạy và nguồn bất đồng vào TEAM. Không kéo/sửa box hoặc calibration tại T1. Nếu một track ngoài FOV thì ghi ngoài FOV, không mặc định là thiếu nhãn.

## ZIP đã chuẩn bị

| Sequence | Đường dẫn ZIP | Trạng thái CVAT |
| --- | --- | --- |
| 01 | C:/My Future/d27-cvat/seq01.zip | task114/job103 đã kiểm |
| 02 | C:/My Future/d27-cvat/seq02.zip | Chưa xác minh task |
| 03 | C:/My Future/d27-cvat/seq03.zip | Chưa xác minh task |
| 04 | C:/My Future/d27-cvat/seq04.zip | Chưa xác minh task |

Mỗi ZIP:20PCD,60ảnh và60calibration sidecar, tổng140entry. Hash/dung lượng trong cvat_packages.csv. ZIP nằm ngoài repo, không đi cùng Git khi clone.

## Khi cần nạp sequence khác để kiểm cờ

Chỉ làm sau T1/T2 và khi được phép kiểm cờ. Kiểm danh sách task trước để tránh tạo trùng; nếu chưa xác minh được task đã có thì dừng. Không đụng task Day26/Build Phase.

Đề dùng scripts/push_cvat_labels.py để tạo task từ ZIP và đẩy labels.json theo chuyển đổi cuboid gốc. Không upload labels.json trực tiếp qua mục Import annotations của UI.

Ví dụ tham khảo cho seq03 khi thực sự đến bước đó, chưa chạy trong phiên này:

```powershell
$PyD27 = (Resolve-Path .\.venv\Scripts\python.exe).Path
$CvatUserD27 = Read-Host 'Tai khoan CVAT local cua ban'
& $PyD27 scripts/push_cvat_labels.py create --seq data/sequence_03 --zip 'C:\My Future\d27-cvat\seq03.zip' --group NHOM47 --host http://localhost:8080 --user $CvatUserD27
if ($LASTEXITCODE -ne 0) { throw 'Dung: import chua thanh cong' }
```

Nhập mật khẩu ở prompt ẩn trên máy; không gửi chat/lưu vào tệp. Sau create phải kiểm số frame,camera,track,cuboid khớp nguồn; không coi log thành công là bằng chứng quan sát.

[Phiếu T1](t1_observation_form.html) · [Checklist/lệnh](manual_checklist.md) · [Kế hoạch QC](review_plan.md)
