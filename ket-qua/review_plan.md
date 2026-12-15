# Kiểm cờ hiện tại · Hạ phụ trách

> Trạngtháihiệntại sauT4: T3 đã commit/push và gắn tag `lock-d27` tại `e28db0c`. Trước khi mở ZIP, nhánh và tag remote được xác minh cùng trỏ đúng commit; SHA-256 ngưỡng khớp bản khóa. Script gốc đã chạy holdout đúng một lần: 20 frame, 10 track/200 bản ghi, xuất 3 cờ tự động; checkpoint holdout đạt. Chưa quan sát CVAT holdout, không xác nhận đúng/sai hoặc nguyên nhân từ riêng kết quả script. QC6có15Hold;chi tiếtmới ởholdout_summary.md vàpost_holdout_status.md. Những đoạnchuẩnbị/chưa-khóa bên dưới làlịch sử,mốcảnh/quan sátkhôngđổi.


Đã kiểm 41 track/808 bản ghi practice. Cả 8 cờ đã được xem mẫu: 5 cờ xác nhận đúng và 3 cờ giữ Hold (calibration, sync, yaw). Audit giữ 21/30 lượt: seq01=8, seq03=10, seq04=3; tối đa 3/track. Hai cờ vận tốc được xác nhận bằng đứt quãng tọa độ nhãn và phép đối chiếu chéo; không ghi thành quan sát đổi ID của Hải. Chưa có cờ sai chắc chắn, chưa khóa hoặc chạy holdout.

| Sequence | Lượt thực tế bảo thủ | Mục kế hoạch chưa xem |
| --- | ---: | ---: |
| 01 | 8 | 0 |
| 02 | 0 | 0 |
| 03 | 10 | 0 |
| 04 | 3 | 0 |
| Tổng | 21 | 0 |

V07–V19 đều có quan sát cả LiDAR/camera từ phiếu. V17 xác nhận hộp quá dài; V07–V10 báo hình chiếu trùng; V11–V12 không thấy đảo hướng; V13–V16 không thấy đổi chỗ. Lời bổ sung gắn đúng các lượt cũ, không thêm audit. Các kế hoạch V01/V03/V05/V06 đã hủy, không coi là đã mở.

Tất cả 8 cờ checked=yes. correct=yes gồm size_drift, size_plausible, no_support và hai implied_speed. no_support chỉ xác nhận thiếu điểm, chưa xác nhận ghost. Hai implied_speed xác nhận đứt quãng tọa độ nhãn theo phép nối chéo mới, không giả nhận xét của Hải là đã thấy đổi ID. Ba cờ còn lại để correct trống, có bằng chứng âm tính và lý do Hold trong check_report.md.

Task seq03:115/job104; seq04:116/job105. Không nạp lại hoặc chạy prepare_review_plan.py để ghi đè tiến độ. Seq03 đã đủ 10/10, không mở ảnh mới. Bốn câu hỏi quan sát đã được trả lời đầy đủ; T3đã khóa/push e28db0c vàT4đã chạy một lần. Nhóm cònxét cácHold;không còn yêu cầu trảlời lặp.
