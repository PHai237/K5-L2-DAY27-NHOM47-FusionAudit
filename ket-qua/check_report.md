# Bảng đúng/sai của bộ kiểm tra · Day 27

Codex hỗ trợ chuẩn bị; T1 chưa có quan sát, ngưỡng T2 đã được Dương duyệt và áp dụng tại bc9bb04 nhưng checkpoint còn chờ T1. Chưa chạy T3, chưa có cờ/quan sát để điền các ô số dưới đây. Không dùng 0/0 hoặc 0% làm precision. Các bằng chứng tự động mới ở `practice_track_evidence.csv`, `practice_camera_frame.csv` và `qc_evidence_status.csv`, không thay việc xác nhận cờ.

| Luật | Sequence | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| calib_step | | | | | | | |
| moving_only | | | | | | | |
| size_plausible | | | | | | | |
| size_drift | | | | | | | |
| implied_speed | | | | | | | |
| no_support | | | | | | | |

Sequence sạch (nếu có) và ngưỡng đã chỉnh vì nó:

Chưa xác nhận sequence sạch; không tự gọi seq02 sạch vì ít cực trị. Ngưỡng đề xuất đã được Dương duyệt và áp dụng vào thresholds.yaml tại bc9bb04; chưa khóa. Chưa có điều chỉnh sau quan sát nào.

Phân biệt đồng bộ và calibration: chưa quan sát thật. Phép đo proxy (theo nhãn, speed median >1 m/s) cho thấy seq01/cam03 frame8–19: median xe đỗ từng frame trong 17.043332–19.490258 px, xe chạy trong 18.251472–22.168072 px. Seq03/cam05 frame0–9: xe đỗ 1.502161–3.518894 px, xe chạy 8.807597–15.497541 px. Đây là min–max của median theo frame, không phải một cặp số ở cùng frame; cần đọc từng dòng `practice_camera_frame.csv` và xác minh bằng mắt trước khi gán SNS/PRC.

Không tính recall: chưa có mẫu số lỗi do nhóm xác nhận; nhánh A đang được chuẩn bị. Không có gold.
