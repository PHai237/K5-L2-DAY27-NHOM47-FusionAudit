# Khung trình bày NHOM47 · Day 27

Khung nháp do Codex hỗ trợ, chưa được thành viên xác nhận. Có bản `present_draft.pdf` 5 trang với số đo thật và nhãn pending; chưa tạo `present.pdf` nộp cuối. Trình bày cuối 6 phút, chất vấn 3 phút; chỉ dùng bảng/biểu đồ/sơ đồ, không dán ảnh dữ liệu hoặc CVAT.

## 1. Ngưỡng và lý do

- Đề xuất riêng chưa áp dụng: calib 0.5 cố định, min_frames3, moving_px6, speed_proxy1, size_cv0.05, yaw120, v_max50, no_support3/min_points10.
- Căn cứ: 40/41 track max dims deviation ≤0.043520 so với seq01/3=0.25; 39/41 max step≤14.067279 m/s so với hai track≈84.45 m/s. Nhóm cần duyệt proposal, chưa có mốc khóa.

## 2. Một cờ đúng và một cờ sai

- Chưa chạy T3, không có cờ đúng/cờ sai được xác nhận hoặc precision để trình bày.
- Có ứng viên cần xem: seq03/track2 yaw180° frame6; track4/6 step84.46/84.44 m/s tại11→12; seq04/track90 zero-support8frame4–11. Khi quan sát thật phải thay slide bằng một cờ đúng và một cờ sai theo đề.

## 3. Calibration hay đồng bộ

- Seq01/cam03 vượt0.5° quy đổi ở8–19; cả proxy xe đỗ/chạy có median residual cao. Seq03/cam05 gap proxy>6px ở0–9, max13.788112px.
- Đây là số từ nhãn và detection2D mô phỏng, chưa xác nhận bằng ảnh; đọc từng camera/frame và so xe đỗ/chạy. Chưa gán nguyên nhân confirmed.

## 4. Sequence 05

- Chưa đủ điều kiện lock, chưa đọc/giải nén/chạy holdout. Không có kết quả hoặc flags_holdout.csv.
- Slide chờ sau khi T1–T3 hoàn tất và lock được phép; không có số đo giả để lấp chỗ trống.

## 5. Quyết định và điều kiện

- QC6 chuẩn bị12 dòng practice camera×sequence, đều chua_kiem/Hold. Mã nguyên nhân và số cờ đúng/sai để trống.
- Cần môi trường CVAT phù hợp, quan sátT1, duyệtT2, kiểmT3 trước quyết định. Không coi các Hold chờ kiểm là kết luận camera lỗi. Bốn Exit ticket do người học tự trả lời.

Nếu nhóm thực sự làm phần cộng điểm, thêm slide 6 và demo tối đa 2 phút trong tổng 6 phút. Chưa có phần cộng điểm được thực hiện.
