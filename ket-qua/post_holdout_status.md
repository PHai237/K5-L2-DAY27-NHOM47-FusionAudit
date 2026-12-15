# Trạng thái sau khóa và T4

> Cập nhật báo cáo cá nhân 2026-12-15T20:46:45+07:00: Bốn báo cáo cá nhân đã có bản nháp đủ nội dung và ba câu Exit ticket mỗi người theo yêu cầu hỗ trợ soạn của user. Tất cả checkpoint cấu trúc, gồm submit, hiện đạt. Các thành viên chưa xác nhận bản nháp; ví dụ nhóm không được ghi thành trải nghiệm cá nhân của người chưa quan sát. Cần đọc, chỉnh và xác nhận trước khi nộp. User đã chấp nhận bản hiện tại và cho phép commit/push; không giả chữ ký hoặc xác nhận nộp LMS của từng người. Xem individual_draft_status.json. Các ghi chú “cònmẫu/submitthiếu4báocáo” bên dưới là trạng thái trước khi soạn.


T3 đã commit/push và gắn tag `lock-d27` tại `e28db0c`. Trước khi mở ZIP, nhánh và tag remote được xác minh cùng trỏ đúng commit; SHA-256 ngưỡng khớp bản khóa. Script gốc đã chạy holdout đúng một lần: 20 frame, 10 track/200 bản ghi, xuất 3 cờ tự động; checkpoint holdout đạt. Chưa quan sát CVAT holdout, không xác nhận đúng/sai hoặc nguyên nhân từ riêng kết quả script.

| Loại cờ holdout | Camera/track | Khoảng frame | Giá trị gốc | Xác nhận |
| --- | --- | --- | --- | --- |
| calib_step | cam01 | 12–19 | 0,75 độ quy đổi | Chưa kiểm CVAT |
| implied_speed | track3 | 14–15 | 95m/s | Chưa kiểm CVAT |
| implied_speed | track8 | 14–15 | 91m/s | Chưa kiểm CVAT |


- T3:taglock-d27=e28db0c đãpush/xácminh trướcZIP.
- T4:scriptgốc gọi đúng1lần,exit0;flags_holdout.csv có3dòng,checked/correct trống.
- T5 kỹthuật:QC6 có15Hold,decision vàbáocáonhóm cậpnhật,present.pdf5slide cókếtquả thật.
- Cònthiếu:4báocáo cánhân/Exit ticket vàxácnhậnphêduyệtQC/LMS. Không tựđiềntrảlời, chữký hoặcxácnhậnnộp.
- Audit21/30giữnguyên;ngưỡng và8tệppractice giữbyte/hash;code/testgốc khôngđổi,CVAT/Docker/WSL khôngthayđổi.

Lệnhkiểm tiếp là `python -m labkit --checkpoint submit` saukhi4thànhviên hoànthiện báocáo. Khôngchạylại lệnhsinholdout. Cóthể chấpnhậnHold theoCHECKPOINTS khi chưakiểm xong,vớiđiềukiện rõràng nhưqc6.csv.
