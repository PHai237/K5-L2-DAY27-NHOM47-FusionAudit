# Guideline và đề xuất ngưỡng · vai Dương

Codex hỗ trợ kỹ thuật ngày 14/12/2026; Dương/nhóm **chưa xác nhận** đề xuất. Không ghi nhận công việc này là Dương đã trực tiếp chạy. Bản áp dụng `thresholds.yaml` vẫn là mẫu với lý do trống. Bản xem xét riêng: [thresholds_proposed.yaml](thresholds_proposed.yaml).

## Phép đo đã thực hiện

Tái sử dụng 4 health CSV và các bảng T2. Bổ sung đo số liệu practice 01–04 bằng helper `local/build_practice_evidence.py`, dùng nguyên `load_context`, `residuals`, `read_pcd_xyz`, `points_in_box` và utility `runs` của bộ kit. Không gọi các hàm rule gắn cờ, không tạo `flags_0N.csv`, không đọc ảnh vào AI hoặc truy cập holdout.

Mã phép đo có thể xem xét đưa vào Git tại `measure_practice.py`; chạy lại bằng `.\.venv\Scripts\python.exe ket-qua/measure_practice.py` khi cần tái lập. Không chạy lại chỉ để tạo thêm kết quả trùng; script chỉ xuất số đo, không tự thay ngưỡng hoặc sinh cờ.

- `practice_track_evidence.csv`: 41 track, tổng 808 bản ghi, gồm max tốc độ từng cặp frame, độ lệch L/W/H so trung vị 3 frame đầu, yaw jump và số điểm trong box.
- `practice_camera_frame.csv`: 240 camera×frame (4×3×20), tổng 1.913 residual có đối sánh theo code gốc; nhóm xe đỗ/chạy là proxy với tốc độ trung vị ngưỡng mặc định 1 m/s, gate 120 px.
- `practice_camera_summary.csv`: 12 camera×sequence. Các cột so tiêu chí template là thống kê mô tả, chưa phải kết quả chạy bộ luật T3.

Lọc điểm hỗ trợ dùng đúng điều kiện sàn `z_point > z_box - h/2 + 0.2`, rồi đếm trong box theo hình học gốc. Không sửa box hoặc calibration.

## Đề xuất để nhóm quyết định

| Key | Đề xuất Codex | Căn cứ đo | Giới hạn phải giữ |
| --- | ---: | --- | --- |
| calib_deg | 0.5 cố định | Tiêu chí đề; seq01/cam03 vượt từ frame 8–19, max 1.161413° | Là góc quy đổi từ residual, không tự gọi là góc xoay vật lý đã đo của camera |
| calib_min_frames | 3 | Đoạn vượt trên dài 12 frame; 11 camera còn lại không vượt | Giữ mặc định, chưa chứng minh 3 là tối ưu |
| moving_px | 6 | Max gap của 11 camera ngoài seq03/cam05 là 4.482197 px; seq03/cam05 >6 px ở frame 0–9, max 13.788112 px | So cùng camera/frame; không dùng residual gộp track để thay gap |
| moving_speed_ms | 1 | Nhóm thấp 25/41 ≤0.75 m/s, nhóm cao 16/41 ≥6.77 m/s | Proxy từ nhãn, không thay xác nhận xe đỗ/chạy |
| size_cv | 0.05 | 40/41 max relative deviation ≤0.043520; seq01/3 đạt 0.25 từ frame 10. Rule dùng 2×ngưỡng =0.10 | Health CV toàn track và độ lệch so 3 frame đầu không đồng nhất |
| yaw_jump_deg | 120 | 40/41 max jump 0°, seq03/2 jump 180° tại frame 6 | Cần kiểm xe có quay đầu thật hay không |
| v_max_car_ms | 50 | 39/41 max step ≤14.067279 m/s; seq03/4 và /6 là 84.458270/84.443851 m/s tại 11→12 | Tốc độ trung vị che bước nhảy, chưa xác nhận ID swap |
| no_support_frames | 3 | seq04/90 có 0 điểm ở cả 8 frame 4–11, 40 track khác luôn ≥336 điểm | Chưa kiểm che khuất hoặc vật ngoài vùng quan sát |
| min_points | 10 | Tách 0 và ≥336 điểm trên practice theo lọc kit | Không suy ra độ nhạy vật xa, không claim đã có nhãn chuẩn |

Giữ `match_gate_px=120`, khoảng kích thước và danh sách 6 luật gốc. Mọi giá trị đề xuất trùng mặc định được giữ vì phân bố đo hỗ trợ bước kiểm đầu tiên; đây không phải kết quả tối ưu hóa hoặc ngưỡng đã khóa. Không có precision/recall hoặc số lỗi thật để chọn tối ưu.

## Chữ ký lỗi để đối chiếu

| Dấu hiệu cần tìm | Giả thuyết | Bằng chứng bổ sung bắt buộc |
| --- | --- | --- |
| Xe đỗ và xe chạy cùng lệch trên một camera từ một frame | Calibration, thường SNS | Kiểm cùng camera/frame và cuboid khớp điểm LiDAR; ghi số px hai nhóm |
| Xe đỗ khớp, xe chạy lệch tăng theo vận tốc | Sync, SNS hoặc PRC | Xem cùng đoạn; số gap chỉ là gợi ý, không chứng minh độ trễ |
| Chỉ một track sai dims/hướng/ID trong khi track khác khớp | LBL | Đối chiếu vật thật, điểm, lịch sử track; không sửa nhãn để che lỗi sensor |
| Box không được điểm và ảnh hỗ trợ | Ghost, LBL hoặc MDL | Kiểm cảnh và nguồn nhãn; số 0 điểm không tự quyết định ai gây lỗi |

Seq02 không có các cực trị nêu trên nhưng chưa thể gọi là sequence sạch. Không có gold. Residual ghép tâm box gần nhất, không phải matching danh tính thật, có thể lẫn vật hoặc bỏ vật ngoài gate/FOV. Sai lệch gần mép ảnh còn chịu giới hạn mô hình méo ống kính của CVAT.

## Điểm duyệt của nhóm

Sau khi có môi trường CVAT phù hợp và hoàn tất quan sát T1, nhóm duyệt hoặc sửa bản đề xuất, ghi người xác nhận thật và lý do. Chỉ khi có xác nhận mới áp dụng vào `thresholds.yaml` và chạy checkpoint `thresholds`; không copy chỉ để qua checker. Sau T2 đạt mới chạy bộ luật T3 và lấy mẫu cờ đúng trình tự. Các dòng checked/correct và audit phải dựa vào quan sát thật.
