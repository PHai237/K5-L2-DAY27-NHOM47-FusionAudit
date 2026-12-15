# Số liệu chuẩn bị chọn ngưỡng T2 · NHOM47

Snapshot phân tích từ health CSV. Phép đo bổ sung từ nhãn/PCD và residual camera×frame ở `practice_*.csv`, lý do proposal riêng ở [guideline.md](guideline.md). Các mục “cần đo thêm” bên dưới nêu giới hạn của bảng health, không phủ nhận phép đo bổ sung; vẫn chưa có ngưỡng được nhóm xác nhận.

Ngày 14/12/2026. Hải chạy script; Dương giữ guideline; Hạ QC; Hùng giữ nhật ký kiêm điều phối. Căn cứ là số đo practice; xác nhận quan sát được ghi riêng.

## Kiểm chứng tổng số

Đọc đúng `track_health_01..04.csv` hiện có và `data/sequence_01..04/labels.json`. Từng track ID và số frame khớp hoàn toàn giữa CSV và nguồn nhãn; không có cặp frame/track trùng. Tổng 41 track và 808 bản ghi cuboid theo frame. Không đọc sequence 05.

| Sequence | Track | Bản ghi cuboid | Track đủ 20 frame | Track thiếu residual | Max size_cv | Max yaw jump (°) | Max l_mean (m) | Max residual trung vị track (px) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 01 | 10 | 200 | 10 | 0 | 0.1111 | 0 | 4.90 | 4.6 |
| 02 | 10 | 200 | 10 | 0 | 0 | 0 | 4.63 | 4.6 |
| 03 | 10 | 200 | 10 | 0 | 0.0210 | 180 | 4.79 | 6.6 |
| 04 | 11 | 208 | 10 | 1 | 0 | 0 | 9.50 | 8.5 |

Đây là số nhãn được giao, chưa phải số nhãn đúng hoặc đã duyệt. Có 40 track đủ 20 frame, còn seq04/track90 có 8 frame.

## Tệp để nhóm sắp xếp và đọc phân bố

- [t2_tracks.csv](t2_tracks.csv): đủ 41 track, giữ toàn bộ 8 cột gốc, thêm thứ hạng giảm dần cho mỗi chỉ số và ghi chú mô tả. Thứ hạng tính trên toàn bộ practice; bằng giá trị thì cùng hạng, sau nhóm bằng nhau có thể nhảy hạng. Không có cờ lỗi hoặc trạng thái checked/correct.
- [t2_distributions.csv](t2_distributions.csv): 25 dòng, gồm 5 chỉ số × (4 sequence + toàn practice), với số mẫu, số thiếu, min, P25, trung vị, P75, P90, P95, max.
- [t2_value_counts.csv](t2_value_counts.csv): 212 dòng cho các giá trị quan sát thực tế, số track bằng giá trị, số lớn hơn, số nhỏ hơn hoặc bằng, danh sách sequence/track tương ứng. Đây là bảng số đếm để so khoảng cách giữa các giá trị, chưa là bộ threshold được chọn.

Tính từ CSV đã được script gốc làm tròn; phân vị dùng nội suy tuyến tính mặc định của NumPy. Không lấy mẫu số 41 cho residual khi chỉ có 40 giá trị hợp lệ. Ô residual thiếu giữ trống.

| Chỉ số trên toàn practice | n | Min | Trung vị | P95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| speed_ms | 41 | 0 | 0.58 | 13.06 | 13.36 |
| l_mean (m) | 41 | 4.21 | 4.48 | 4.79 | 9.50 |
| size_cv | 41 | 0 | 0 | 0.0208 | 0.1111 |
| max_yaw_jump_deg | 41 | 0 | 0 | 0 | 180 |
| median_residual_px | 40 | 1.4 | 2.55 | 4.89 | 8.5 |

Trung vị/P95 của residual ở đây là phân vị của **40 giá trị trung vị track** đã gộp qua frame/camera, không phải phân vị của toàn bộ phép đo hình chiếu hoặc số đo theo từng camera.

## Các track có chỉ số khác biệt cần xem xét

Tiêu chí ghi chú mô tả: size_cv khác 0; yaw jump khác 0; chiều dài trung bình ngoài khoảng [3,6] m của template; thiếu frame/residual; hoặc residual trung vị lớn nhất trong sequence. Không dùng các ghi chú này làm kết luận lỗi.

| Seq / track | Số liệu thực tế | Ý nghĩa và giới hạn |
| --- | --- | --- |
| 01 / 3 | size_cv 0.1111, l_mean 4.90 m | Cao nhất toàn practice về hệ số biến thiên kích thước; cần xem diễn biến và bằng chứng trước khi kết luận |
| 03 / 4 | size_cv 0.0208 | Khác 0, nhỏ hơn rõ rệt so với 01/3; chưa xác nhận lỗi |
| 03 / 6 | size_cv 0.0210 | Tương tự 03/4; chưa xác nhận lỗi |
| 03 / 2 | max_yaw_jump_deg 180 | Nhảy hướng lớn nhất; chưa xác nhận bằng CVAT hoặc xác định khoảng frame từ bảng tổng hợp này |
| 04 / 5 | l_mean 9.50 m; residual trung vị 8.5 px | Chiều dài trung bình ngoài khoảng template, residual lớn nhất seq04; chưa xác định nhãn/class/calibration nào sai |
| 04 / 90 | 8 frame, speed_ms 0, residual trống | Ít frame hơn các track khác; trống residual không đồng nghĩa bằng 0, không đủ kết luận ghost/no-support |
| 01 / 1 | residual trung vị 4.6 px | Lớn nhất seq01, chỉ là thứ hạng |
| 02 / 8 | residual trung vị 4.6 px | Lớn nhất seq02, không kết luận seq02 sạch hoặc lỗi |
| 03 / 10 | residual trung vị 6.6 px | Lớn nhất seq03; chưa tách camera/đồng bộ/calibration |

## Bằng chứng ban đầu phục vụ lựa chọn threshold

| Ngưỡng / cấu hình | Bằng chứng hiện có | Nhóm cần cân nhắc hoặc đo thêm |
| --- | --- | --- |
| `calib_deg` | Đề cố định 0.5° | Giữ nguyên; residual trung vị track không đủ thay cho residual camera theo frame |
| `calib_min_frames` | Health không chứa chuỗi residual theo camera/frame | Cần chuỗi liên tiếp vượt tiêu chí; chưa suy ra được từ số frame có nhãn |
| `moving_speed_ms` | 25/41 track có speed_ms ≤0.75; 16/41 có speed_ms ≥6.77; không có giá trị trong khoảng mở (0.75,6.77) | Đây là khoảng trống trên tốc độ trung vị từ nhãn; xác minh xe đỗ/xe chạy, không coi việc phân nhóm số là quan sát thật |
| `moving_px` | Residual hiện gộp theo track | Cần chênh residual trung vị xe chạy trừ xe đỗ trên cùng camera/frame; không lấy 2.55 px toàn bộ track làm ngưỡng |
| `size_cv` | 38/41 bằng 0; 1 track 0.0208; 1 track 0.0210; 1 track 0.1111 | Đọc cả bốn sequence; rule gốc so độ lệch kích thước từng frame với trung vị 3 frame đầu, ngưỡng là **2 × size_cv**. CV trong bảng health và phép so trong rule là hai đại lượng khác nhau, không suy thẳng số cờ từ bảng này |
| `yaw_jump_deg` | 40/41 bằng 0; 1/41 bằng 180° | Nhóm phải kiểm bối cảnh quay đầu, nhãn và đoạn frame; chưa chốt giá trị từ phân bố hai điểm |
| `v_max_car_ms` | Health có speed_ms trung vị, max của các trung vị là 13.36 m/s | Rule gốc dùng tốc độ từng cặp frame, có thể lớn dù trung vị thấp. Cần đo các bước thời gian trước khi quyết định hoặc kết luận không có ID swap |
| `no_support_frames`, `min_points` | Chưa có số điểm LiDAR trong box hoặc chuỗi thiếu hỗ trợ | Không suy ra từ 8 frame của track90 hoặc residual trống; cần phép đếm điểm và chuỗi liên tiếp |
| `car_size_range` | 40/41 l_mean trong [3,6] m; 1/41 ngoài khoảng | Rule dùng từng frame với cả l/w/h. Trung bình chiều dài không đại diện đầy đủ cho kiểm kích thước |

Không có cờ được xác nhận nên chưa tính precision/recall, chưa gán mã nguyên nhân hoặc Release/Hold/Rework. P95 chỉ là thống kê, không phải ngưỡng nhóm đã chọn.

## Tái tạo và bảo toàn

Đã chạy helper tổng hợp riêng `local/prepare_t2_tables.py` (bị Git bỏ qua); không sửa script kiểm định gốc:

```powershell
.\.venv\Scripts\python.exe local/prepare_t2_tables.py
```

Biên nhận `local/t2_tables_receipt.json` lưu kiểm đếm và SHA-256. Bốn health CSV đầu vào, thresholds, audit và QC giữ nguyên byte trước/sau phép tổng hợp. Phép tổng hợp này không sinh cờ; kết quả bộ kiểm hiện có8cờ ở flags_01..04.csv.

CVAT hiện2.85.0, task114/job103 đã nạp. T1 đã được Hải ghi nhận cho track1/7; cam03 của track1 còn chưa rõ. Ngưỡng đã được Dương duyệt tại bc9bb04; các bảng dưới là căn cứ tại thời điểm chuẩn bị, số đo bổ sung ở guideline.md và practice_track_evidence.csv. [Hướng dẫn import T1](cvat_import_T1.md) ghi đường dẫn có thật và thao tác con người. T1 đã có ghi nhận người xem và team/thresholds đã đạt; các số đo riêng không thay bằng chứng quan sát. Holdout/tag còn chờ đúng điều kiện.
