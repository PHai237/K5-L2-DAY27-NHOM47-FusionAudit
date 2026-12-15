# Quy trình QC · Hạ phụ trách

> Trạngtháihiệntại sauT4: T3 đã commit/push và gắn tag `lock-d27` tại `e28db0c`. Trước khi mở ZIP, nhánh và tag remote được xác minh cùng trỏ đúng commit; SHA-256 ngưỡng khớp bản khóa. Script gốc đã chạy holdout đúng một lần: 20 frame, 10 track/200 bản ghi, xuất 3 cờ tự động; checkpoint holdout đạt. Chưa quan sát CVAT holdout, không xác nhận đúng/sai hoặc nguyên nhân từ riêng kết quả script. QC6có15Hold;chi tiếtmới ởholdout_summary.md vàpost_holdout_status.md. Những đoạnchuẩnbị/chưa-khóa bên dưới làlịch sử,mốcảnh/quan sátkhôngđổi.


Đã kiểm 41 track/808 bản ghi practice. Cả 8 cờ đã được xem mẫu: 5 cờ xác nhận đúng và 3 cờ giữ Hold (calibration, sync, yaw). Audit giữ 21/30 lượt: seq01=8, seq03=10, seq04=3; tối đa 3/track. Hai cờ vận tốc được xác nhận bằng đứt quãng tọa độ nhãn và phép đối chiếu chéo; không ghi thành quan sát đổi ID của Hải. Chưa có cờ sai chắc chắn, chưa khóa hoặc chạy holdout.

QC6 có 12 dòng camera×sequence practice, vẫn `chua_kiem/Hold` ở phạm vi toàn camera với điều kiện mở lại riêng. Đây là mức độ bao phủ kiểm tra, không khẳng định mọi camera hỏng. Cờ ở cấp track không được nhân vào cả ba camera; vì vậy số cờ và nguyên nhân camera còn trống khi chưa được xác nhận.

| Mã | Dùng khi có bằng chứng | Giới hạn |
| --- | --- | --- |
| LBL | Kích thước, hướng, ID hoặc nhãn cuboid sai; ghost cũng chấp nhận LBL | Không xác nhận hướng vật từ cuboid đối xứng hoặc riêng số yaw lớn |
| MDL | Box ma tiền gán nhãn; rubric chấp nhận LBL/MDL cho ghost | Thiếu điểm chưa tự chứng minh ghost hoặc mô hình là nguồn lỗi |
| SNS | Calibration hoặc đồng bộ có bằng chứng | Cần tách phép chiếu ảnh, độ ôm điểm và proxy residual |
| PRC | Lỗi đồng bộ/quy trình có bằng chứng | Không gán chỉ vì dữ liệu chưa được kiểm |

Release chỉ khi đủ bằng chứng cho đúng đơn vị. Hold khi chưa rõ hoặc chưa kiểm đủ, có điều kiện cụ thể. Rework khi lỗi được xác nhận, giới hạn đúng camera/track/đoạn và có điều kiện kiểm lại. Các đề nghị Rework hiện tại chưa có phê duyệt nhóm hoặc thay đổi nhãn.

Năm cờ được xác nhận gồm hai lỗi kích thước theo quan sát Hải và số nhãn, thiếu điểm track90 tại mẫu4/11 và metadata, hai đứt quãng quỹ đạo theo ID ở bước11→12 từ đối chiếu tọa độ. IDswap là suy luận số liệu, không phải lời Hải đã nhìn thấy đổi chỗ. Nhận xét âm tính/trùng của Hải được giữ nguyên.

Ba cờ calibration/sync/yaw giữ Hold. Không đổi ngưỡng để ép khớp, không tạo cờ sai cho slide. Đã xem tất cả cờ của mỗi luật vì số cờ dưới3; chưa công bố precision hoàn chỉnh hoặc recall. Precision riêng implied_speed2/2; ba loại đã chốt còn lại mỗi loại1/1.

Phụ trách nhật ký là Hùng; người trực tiếp cung cấp quan sát hiện có là Hải/P1. Không thêm lượt do câu trả lời bổ sung; 6 LiDAR-only để cam trống,2camera-only và13cảhai. T1/frame0 miễn quỹ ghi riêng. Không tự điền câu trả lời cá nhân, ghi phê duyệt của Hạ/cả nhóm, mở holdout hoặc tạo tag/commit/push.
