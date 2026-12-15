# Trạng thái T1 · Hải phụ trách

Hải đã gửi ghi nhận cho task114/job103, sequence01/frame0. Track1: cam01 trùng,cam03 chưa rõ,cam05 trùng; theo ghi nhận LiDAR trước có điểm vượt nóc/bên phải. Track7: LiDAR lệch ở Top/Side; cả3camera trùng. Giữ nguyên nhận xét chưa rõ và chưa đo mức vượt.

Track1/7 được chọn làm proxy tốc độ thấp/cao từ chuỗi nhãn (khoảng0,580/13,055m/s); không tuyên bố thấy chuyển động từ một frame tĩnh. Nguồn quan sát: [t1_observation.json](t1_observation.json). Đối chiếu metadata task114:20frame/60ảnh camera/10track/200cuboid khớp nguồn; không import lại.

Checkpoint team và thresholds đạt. Checker flags đạt cấu trúc, chưa thay xác nhận8cờ T3. Lượt T1 frame0 miễn quỹ, audit tính quỹ vẫn0dòng. Không điền checked/correct từ lượt làm quen này. Còn nguyên nhân/mức độ sai lệch LiDAR chưa xác nhận; chưa chốt Release/Rework.

Test gốc tests/test_labkit.py phụ thuộc chuỗi mẫu Nguyen Van An để tạo ca thiếu tên; TEAM cá nhân hóa không còn chuỗi đó nên fixture lỗi. Giữ nguyên test và logic gốc.

Tiếp tục [kế hoạch kiểm8cờ](review_plan.md), ghi audit thật và cập nhật QC. Chưa chạy holdout, tạo tag hoặc commit/push. [Biên nhận checkpoint](t1_checkpoint_receipt.json).
