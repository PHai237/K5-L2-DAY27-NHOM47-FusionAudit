# Thao tác import CVAT cho T1 · NHOM47

> **Trạng thái 15/12/2026:** CVAT 2.85.0 đã nâng với backup/restore-test, check_setup đạt; Dương đã duyệt/applied ngưỡng tại bc9bb04. **Seq01 đã nạp tại task 114/job 103**, kiểm metadata và 200 cuboid qua DB chỉ đọc đạt; T1 còn chờ quan sát thật. [Biên nhận hiện tại](status_20261215.md); [checklist/lệnh hiện tại](manual_checklist.md). Nội dung bên dưới giữ như snapshot lịch sử; các câu chưa nâng/chưa duyệt mô tả phiên trước.

Đối chiếu `ngay-27/lab-27.md` mục T1, `CHECKPOINTS.md`, `scripts/build_cvat_task.py` và `scripts/push_cvat_labels.py`. Đây là hướng dẫn chuẩn bị, chưa tạo task hoặc nạp annotation trên CVAT trong phiên này.

## Điều kiện và tệp đã có

API được kiểm lại ngày 14/12/2026: CVAT **2.83.0**, thấp hơn yêu cầu ≥2.84.0 của đề để chiếu cuboid lên ảnh camera. Dừng phần xác nhận hình chiếu cho đến khi người dùng/coach cung cấp môi trường phù hợp hoặc hướng dẫn xử lý. Không nâng cấp, đổi cấu hình Docker/WSL hoặc chạy script upgrade trong phiên này.

| Tệp / task | Giá trị |
| --- | --- |
| ZIP dữ liệu seq01 có thật | `C:\My Future\d27-cvat\seq01.zip` |
| Đường dẫn ZIP từ gốc repo | `..\d27-cvat\seq01.zip` |
| Nhãn nguồn cuboid seq01 | `C:\My Future\K5-L2-DAY27-NHOM47-FusionAudit\data\sequence_01\labels.json` |
| Tên task theo đề | `D27-NHOM47-seq01` |
| Dữ liệu kỳ vọng của ZIP | 20 PCD + 60 JPG + 60 calibration sidecar = 140 entry, 20 frame × 3 camera |
| Cuboid nguồn seq01 | 10 track, 200 bản ghi cuboid theo frame; chưa QC |

ZIP chỉ chứa point cloud, ảnh và calibration, **không chứa annotation cuboid**. `labels.json` có schema riêng của lab, không phải bản export annotation CVAT; không chọn tệp này trong chức năng upload annotation thông thường của giao diện. Script `push_cvat_labels.py` chuyển nhãn nguồn thành Track 3D qua SDK và ánh xạ frame theo tên tệp.

Theo yêu cầu kỹ thuật tập trung mới, đã chuẩn bị đủ 4 ZIP trên máy hiện tại, chưa upload: `C:\My Future\d27-cvat\seq01.zip`, `seq02.zip`, `seq03.zip`, `seq04.zip`. Mỗi ZIP có 20 frame/140 entry, CRC và đối chiếu byte/sidecar đạt. Hash và dung lượng chính xác ở `cvat_packages.csv`. Hải giữ vai script, Dương guideline, Hạ QC, Hùng nhật ký; Codex hỗ trợ tập trung, không yêu cầu Agent riêng hoặc tự chạy trên ba máy khác. Không chia sẻ tài khoản; chưa thay đổi task CVAT.

## Cách dùng đúng script của đề

Con người thực hiện trên môi trường CVAT đã đạt yêu cầu, từ gốc repo. Đây là một lệnh vừa tạo/nạp task vừa đẩy cuboid; không cần tạo task thủ công trước:

```powershell
$PyD27 = (Resolve-Path .\.venv\Scripts\python.exe).Path
& $PyD27 check_setup.py --data data --cvat-url http://localhost:8080
# Chỉ tiếp tục nếu kiểm môi trường đạt và đã được phép thay đổi task CVAT.
$CvatUserD27 = Read-Host 'Tai khoan CVAT local cua Hai'
& $PyD27 scripts/push_cvat_labels.py create --seq data/sequence_01 --zip ../d27-cvat/seq01.zip --group NHOM47 --host http://localhost:8080 --user $CvatUserD27
```

Nhập mật khẩu tại prompt của script, không lưu mật khẩu trong repo. Lệnh thiết lập label `Car` cùng thuộc tính text `track_id` bất biến. Sau khi chạy thành công, kiểm task có 20 frame và cuboid được nạp; thông báo mong đợi từ script là đã đẩy 10 Track, nhưng chỉ ghi nhận thành công khi lệnh thực sự chạy và kiểm trên task.

Nếu đã có một task cùng tên, `create` sẽ dùng lại task đó. Nếu task đã có annotation, script giữ nguyên và không nạp lại. Nếu có nhiều task trùng tên, script dừng. Khi gặp các trường hợp này, con người kiểm ID/task trước, không xóa annotation, tạo thêm task trùng hoặc coi thông báo giữ nguyên là đã xác minh nhãn đúng.

## Nếu cần tạo task bằng giao diện thủ công

Đây là cách thay thế cho phần tạo task của lệnh `create`, chỉ dùng khi môi trường đã phù hợp. Không làm cả hai cách để tạo hai task trùng tên.

1. Đăng nhập CVAT local bằng tài khoản riêng. Tại danh sách Tasks, chọn tạo task mới, đặt tên `D27-NHOM47-seq01`. Tạo task độc lập với label riêng để khớp script.
2. Tạo label tên đúng `Car`, loại `any` như `LABEL_SPEC` trong script. Thêm thuộc tính `track_id` kiểu text, bất biến (`mutable=false`), giá trị mặc định rỗng. Có thể đối chiếu trực tiếp cấu hình trong `scripts/push_cvat_labels.py`.
3. Chọn dữ liệu local và chọn nguyên ZIP `C:\My Future\d27-cvat\seq01.zip`. Giữ các PCD, ảnh và sidecar trong cấu trúc gói, không upload riêng ảnh để tạo task 2D.
4. Tạo task, chờ xử lý dữ liệu. Kiểm task là point cloud/3D, có 20 frame và các ảnh liên quan cam01/cam03/cam05. Nếu sai loại task hoặc số frame, dừng để kiểm gói/task.
5. Ghi task ID thật trong URL trang task. Task cần trống annotation trước khi nạp cuboid. Chạy lệnh `push` dưới đây với ID thật; không dùng trực tiếp JSON lab trong chức năng upload annotation của UI.

```powershell
$PyD27 = (Resolve-Path .\.venv\Scripts\python.exe).Path
$TaskIdD27 = Read-Host 'ID task 3D seq01 trong, lay tu URL CVAT'
$CvatUserD27 = Read-Host 'Tai khoan CVAT local'
& $PyD27 scripts/push_cvat_labels.py push --labels data/sequence_01/labels.json --task $TaskIdD27 --host http://localhost:8080 --user $CvatUserD27
```

Script `push` sẽ dừng nếu task đã có shapes/tracks/tags; không ghi đè. Phải chọn task đúng sequence: script này không tự xác nhận người dùng đã chọn đúng ZIP/sequence qua task ID.

## Quan sát bắt buộc để hoàn tất T1

1. Mở job của task seq01 ở frame 0. Bật khung ảnh liên quan cam01, cam03, cam05 để xem cuboid chiếu lên ảnh.
2. Nhóm chọn một xe đỗ và một xe chạy, ghi lại track ID thật; so ảnh, điểm LiDAR và cuboid để xác định nguồn nào đang bất đồng hoặc các nguồn đang khớp. Không tự sửa nhãn/calibration để làm hình chiếu khớp.
3. Tự điền ba ô T1 trong `TEAM.md` dựa trên quan sát. Giữ tên/vai đã phân công. Theo sổ lệnh gốc, lượt khởi động frame 0 seq01 không tính quỹ; các lượt xác nhận cờ sau đó cần Hùng ghi `audit_log.csv`, tối đa 30 toàn nhóm, 10/sequence, 3/track.
4. Chạy `team`; checker đạt chỉ xác nhận cấu trúc, còn nhóm phải có quan sát thực tế. Sau T1, nhóm dùng bảng chuẩn bị T2 để tự chọn ngưỡng và ghi lý do, giữ `calib_deg=0.5`.

```powershell
.\.venv\Scripts\python.exe -m labkit --checkpoint team
```

Seq02–04 đã đóng gói. Khi được phép import và có CVAT phù hợp, dùng đúng nhãn nguồn của từng sequence. Không chạy lại đóng gói để tránh ghi đè ZIP đã kiểm. Lệnh dưới chỉ là ví dụ tái tạo nếu một ZIP thực sự thiếu:

```powershell
# Doi 02 thanh 03/04 tren may Ha/Hung; thu muc dau vao phai la practice cua sequence do.
$SeqD27 = '02'
.\.venv\Scripts\python.exe scripts/build_cvat_task.py --seq "data/sequence_$SeqD27" --out "../d27-cvat/seq$SeqD27.zip"
# Sau do dung lenh create voi cung --seq va --zip, --group NHOM47 va tai khoan rieng.
```

Điểm dừng hiện tại là yêu cầu CVAT/quan sát T1. Không có thao tác nâng cấp, import, mở ảnh, xác nhận cờ, chọn threshold hoặc chạy sequence 05 được thực hiện trong phiên này. Không tạo tag, commit hoặc push.

Checklist thủ công gộp duy nhất và thứ tự lệnh cập nhật tại [manual_checklist.md](manual_checklist.md); phần ngưỡng hiện chỉ có đề xuất riêng, chưa được áp dụng.
