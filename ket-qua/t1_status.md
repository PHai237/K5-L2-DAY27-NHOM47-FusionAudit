# Trạng thái T1 và số liệu chuẩn bị · NHOM47

> **Trạng thái 15/12/2026:** CVAT 2.85.0 đã nâng với backup/restore-test, check_setup đạt; Dương đã duyệt/applied ngưỡng tại bc9bb04. **Seq01 đã nạp tại task 114/job 103**, kiểm metadata và 200 cuboid qua DB chỉ đọc đạt; T1 còn chờ quan sát thật. [Biên nhận hiện tại](status_20261215.md); [checklist/lệnh hiện tại](manual_checklist.md). Nội dung bên dưới giữ như snapshot lịch sử; các câu chưa nâng/chưa duyệt mô tả phiên trước.

Snapshot của phiên T1 trước. Phiên kỹ thuật tập trung đã bổ sung số đo, đề xuất, QC6 chờ kiểm và bốn ZIP; trạng thái mới ở [coordination.md](coordination.md). Các ghi chú template/QC chỉ header trong snapshot này không mô tả hồ sơ mới nhất.

Ngày kiểm lại: 14/12/2026 (GMT+7). Giữ phân công: Hải chạy script, Dương giữ guideline, Hạ QC, Hùng giữ nhật ký kiêm điều phối.

## Đối chiếu checkpoint T1

Nguồn: `CHECKPOINTS.md`, `ngay-27/lab-27.md` mục T1, `README.md` và `docs/lab-day27.html`. T1 không chỉ là điền bảng thành viên:

| Yêu cầu | Trạng thái thực tế |
| --- | --- |
| TEAM đủ Họ tên, MSSV, bí danh, vai cho 4–5 người | Đủ 4 thành viên thật từ Day 26; giữ phân công, email chưa cung cấp |
| Kiểm môi trường và dữ liệu practice | `check_setup.py --data data` exit 0; `pip check` exit 0 |
| CVAT local đáp ứng chiếu cuboid trên ảnh | API trả server 2.83.0, thấp hơn ≥2.84.0 theo đề; check có CVAT exit 1 |
| Đóng gói seq01 ngoài repo | Đã tạo `C:/My Future/d27-cvat/seq01.zip` bằng script gốc |
| Task `D27-NHOM47-seq01` có cuboid từ labels.json | Chưa thực hiện trong phiên này; không đăng nhập, tạo task hoặc đẩy nhãn lên CVAT |
| Nhóm xem frame 0 seq01, chọn xe đỗ/xe chạy, ghi ba nhân chứng | Chưa quan sát; ba ô T1 trong TEAM giữ nguyên placeholder |
| `python -m labkit --checkpoint team` | Exit 1 do placeholder T1, chưa qua checkpoint |

`labkit --checkpoint team` chỉ soát cấu trúc TEAM và tệp dữ liệu lọt vào Git; không tự xác minh task, phiên bản CVAT hoặc quan sát người học. Vì vậy phải hoàn thành cả yêu cầu thực tế, không chỉ làm checker báo đạt.

## Dữ liệu và đầu ra thật

Đã kiểm lại đúng 01–04, không đọc gói holdout hoặc sequence 05. Đối chiếu 332 tệp với biên nhận SHA-256 từ ZIP practice ở phiên setup: không thiếu, thừa hoặc lệch hash. Mỗi sequence có 3 JSON bắt buộc, 20 frame nhãn, 20 PCD và 20 JPG cho mỗi cam01/cam03/cam05. Bảng kiểm kê: `t1_preflight.csv`.

ZIP seq01: 3.098.037 byte, 140 entry gồm 20 PCD + 60 JPG + 60 calibration sidecar. CRC đạt; PCD/JPG khớp byte nguồn; sidecar khớp hàm `sidecar()` gốc dùng calibration giao kèm. Không dùng `--perturb` hoặc `--key`, không sửa calibration.

SHA-256 ZIP seq01: `db59a27c32d15d1563de834fbf4757e008d2c7c3a6792a5432a87af29086d3a3`. Biên nhận kỹ thuật riêng: `local/t1_cvat_package_check.json`; ZIP nằm ngoài repo và chưa upload.

## Bảng sức khỏe phục vụ nhóm đọc số liệu

Người dùng xác nhận coach đã cho phép AI trên mã/số liệu trong hội thoại ngày 14/12/2026. README và bảng công cụ HTML ghi `labkit --health` không giới hạn lượt chạy trên practice. Đã chạy phần đo độc lập với CVAT để chuẩn bị T2; không coi đây là xác nhận T1 hoàn tất hoặc ngưỡng T2 đã chốt. Không chạy phần `--out` sinh cờ T3.

Lệnh đã chạy, cả 4 lần exit 0:

```powershell
$env:PYTHONUTF8 = '1'
foreach ($s in '01','02','03','04') {
    .\.venv\Scripts\python.exe -m labkit --health "sequence_$s"
    if ($LASTEXITCODE -ne 0) { throw "Health sequence_$s failed" }
}
```

Đầu ra gốc: `track_health_01.csv`, `track_health_02.csv`, `track_health_03.csv`, `track_health_04.csv`. Labkit dùng `scripts/thresholds.yaml` mặc định; không sửa bản ngưỡng nhóm. Bảng tổng hợp dưới đây được tính lại từ các CSV đã làm tròn do script gốc xuất; dữ liệu máy đọc nằm ở `track_health_summary.csv`.

| Sequence | Track | Bản ghi cuboid theo frame | Min–max speed_ms | Max size_cv | Max yaw jump (°) | Max l_mean (m) | Trung vị các residual trung vị track (px) |
| --- | ---: | ---: | --- | ---: | ---: | ---: | ---: |
| 01 | 10 | 200 | 0.36–13.36 | 0.1111 | 0 | 4.90 | 3.10 |
| 02 | 10 | 200 | 0.41–13.06 | 0 | 0 | 4.63 | 2.50 |
| 03 | 10 | 200 | 0.42–12.88 | 0.0210 | 180 | 4.79 | 2.10 |
| 04 | 11 | 208 | 0–13.14 | 0 | 0 | 9.50 | 2.45 |

Tổng 41 track, 808 bản ghi cuboid theo frame; đây là các nhãn được giao, không phải số nhãn đã QC hoặc số nhãn đúng. Theo CSV:

- `size_cv`: 38/41 track bằng 0, 40/41 ≤0.021; seq01/track3 cao nhất 0.1111.
- `max_yaw_jump_deg`: 1/41 track khác 0, là seq03/track2 với 180°.
- `l_mean`: 40/41 trong khoảng mặc định [3,6] m; seq04/track5 là 9.50 m.
- `speed_ms`: 25/41 ≤1 m/s, 16/41 >1 m/s theo ngưỡng phân nhóm mặc định. Đây là tốc độ trung vị suy ra từ nhãn, chưa phải xác nhận xe đỗ/chạy bằng mắt.
- Residual có số cho 40/41 track: trung vị của 40 giá trị trung vị track là 2.55 px, min–max 1.4–8.5 px. Seq04/track90 có 8 frame và ô residual trống; không thay bằng 0 hoặc kết luận box ma.

Các số khác biệt trên chỉ là nơi nhóm nên xem xét, chưa là cờ đã xác nhận hoặc nguyên nhân gốc. Không kết luận seq02 sạch từ các số tổng hợp. `speed_ms` là trung vị bước liên tiếp nên có thể che một bước nhảy ID; residual gộp theo track qua các camera/frame có thể che lệch camera hoặc đoạn ngắn. Bảng này chưa tách được calibration khỏi đồng bộ và không đo số điểm LiDAR hỗ trợ.

Không tự chốt `size_cv`, yaw, vận tốc hoặc các ngưỡng khác từ vài giá trị nổi bật. Dương cùng nhóm cần đọc phân bố toàn bộ, chọn ngưỡng và lý do; giữ `calib_deg=0.5`. `thresholds.yaml` hiện vẫn giống template, lý do trống.

## Nguyên nhân test lỗi

Đã tái hiện `python tests/test_labkit.py`: exit 1 tại dòng 82. Test gốc đọc `TEAM.md` hiện tại rồi thay các dòng thành viên mẫu bằng tên giả, sau đó dùng `real_team.replace("Nguyen Van An", "...")` để tạo ca thiếu họ tên.

Kiểm trực tiếp biểu thức `real_team` trong AST của test gốc: không có chuỗi `Nguyen Van An`, và phép thay ở ca lỗi không thay đổi văn bản. Các dòng thành viên đã cá nhân hóa không còn khớp chuỗi mẫu mà test tìm. Do đó ca dự kiến thiếu tên vẫn là TEAM có tên thật, khiến assertion thất bại. Đây là sự phụ thuộc của fixture vào nội dung TEAM mẫu, không phải bằng chứng thuật toán fusion sai.

Đã lấy đúng các tệp tracked của HEAD bằng `git show` vào thư mục tạm, chạy lại test gốc: exit 0, `test_labkit: OK`. Fixture do test tự tạo chỉ nằm trong thư mục tạm; không dùng làm kết quả lab. Giữ nguyên test và logic gốc, không sửa TEAM để ép test đạt.

## Điểm dừng và thao tác con người

T1 vẫn chưa hoàn tất. Đã kiểm lại checkpoint `thresholds`: exit 1 vì quan sát T1 còn trống và 6 ngưỡng chưa có lý do; không còn lỗi thiếu 4 bảng health. Đây là kiểm cấu trúc, chưa xác nhận hoàn tất T2. Các mẫu audit/QC chưa có dòng quan sát; `checked/correct`, precision, quyết định và Exit ticket chưa được điền. Chưa có `flags_01..04.csv` hoặc kết quả holdout.

Kiểm cuối: `git diff --check` đạt, không có thay đổi ở logic/script/test/template gốc, các khối lệnh PowerShell trong tài liệu phân tích cú pháp đạt. Các tệp audit/QC và thresholds giữ nguyên byte của mẫu. Không có dữ liệu bị Git theo dõi; HEAD vẫn `dea0e81`, staging rỗng, chưa có tag local.

1. Người dùng/coach cần cung cấp môi trường CVAT đáp ứng ≥2.84.0 hoặc hướng dẫn xử lý phiên bản hiện tại. Phiên này không nâng cấp, khởi động lại hoặc đổi cấu hình CVAT/Docker/WSL.
2. Trên môi trường phù hợp, con người tạo/nạp task 3D từ ZIP seq01 và cuboid `data/sequence_01/labels.json`, bằng tài khoản local riêng. Lệnh tạo task bên dưới là thao tác **chưa chạy** vì giới hạn không thay đổi CVAT.
3. Mở job `D27-NHOM47-seq01`, frame 0, bật cam01/cam03/cam05; chọn một xe đỗ và một xe chạy; so ảnh, điểm LiDAR và cuboid. Nhóm tự ghi track ID và nhân chứng bất đồng (hoặc khớp nếu thực sự quan sát vậy) vào mục T1 của TEAM. Không sửa cuboid chỉ vì hình chiếu lệch. Theo sổ lệnh gốc, lượt khởi động frame 0 này không tính quỹ.
4. Nhóm chốt nhánh, chạy lại `team`; sau khi T1 hoàn tất, Dương cùng nhóm dùng các bảng sức khỏe đã có để chọn ngưỡng ở T2. Các lượt mở ảnh xác nhận cờ sau khởi động phải do Hùng ghi nhật ký, giữ quỹ 30/10/3.

Lệnh tiếp theo, chạy từng bước đúng điều kiện:

```powershell
# Kiểm chỉ đọc, hiện vẫn thất bại vì phiên bản CVAT:
.\.venv\Scripts\python.exe check_setup.py --data data --cvat-url http://localhost:8080

# Chỉ con người thực hiện khi CVAT đạt yêu cầu và cho phép tạo task:
$CvatUserD27 = Read-Host 'Tai khoan CVAT local'
.\.venv\Scripts\python.exe scripts/push_cvat_labels.py create --seq data/sequence_01 --zip ../d27-cvat/seq01.zip --group NHOM47 --host http://localhost:8080 --user $CvatUserD27

# Sau khi đã quan sát thật và tự điền T1 trong TEAM:
.\.venv\Scripts\python.exe -m labkit --checkpoint team

# Sau khi nhóm đã chọn ngưỡng và ghi lý do ở T2:
.\.venv\Scripts\python.exe -m labkit --checkpoint thresholds
```

Nhập mật khẩu khi script hỏi; không ghi vào repo. Không tạo task 02–04 trên máy này trong phiên tiếp tục; mỗi sequence theo máy được phân công. Các lệnh trên là hướng dẫn thao tác sau, không phải bằng chứng đã thực hiện.

Không đọc/chạy holdout 05, không đổi Build Phase, không sửa nhãn hoặc logic kiểm định, không tạo tag `lock-d27`, không stage/commit/push. Không đưa ảnh vào AI. Cách kiểm gợi ý AI: chạy script gốc, đối chiếu lại CSV, hash và sidecar; nhóm tiếp tục kiểm trên CVAT trước khi xác nhận bất cứ lỗi nào.
