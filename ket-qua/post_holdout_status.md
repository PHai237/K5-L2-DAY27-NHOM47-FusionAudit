# Trạng thái sau khóa và T4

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
