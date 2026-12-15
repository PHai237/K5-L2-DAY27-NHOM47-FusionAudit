# Quyết định bàn giao · Day27

Phụ trách: Hạ. Đây là đề nghị dựa trên bằng chứng hiện có, chưa ghi là Hạ hoặc cả nhóm đã phê duyệt; không sửa nhãn/dữ liệu trong phiên này.

Đã kiểm 41 track/808 bản ghi practice. Cả 8 cờ đã được xem mẫu: 5 cờ xác nhận đúng và 3 cờ giữ Hold (calibration, sync, yaw). Audit giữ 21/30 lượt: seq01=8, seq03=10, seq04=3; tối đa 3/track. Hai cờ vận tốc được xác nhận bằng đứt quãng tọa độ nhãn và phép đối chiếu chéo; không ghi thành quan sát đổi ID của Hải. Chưa có cờ sai chắc chắn, chưa khóa hoặc chạy holdout.

| Đơn vị nhỏ nhất | Đề nghị | Căn cứ | Điều kiện |
| --- | --- | --- | --- |
| Seq01/track3/10–19 | Rework, LBL | Hải thấy box quá dài ở10 so9; nhãn length+25% | Người có quyền sửa xác nhận kích thước, kiểm cả đoạn và so trước/sau; không nhân lỗi vào mọi camera |
| Seq04/track5/0–19 | Rework, LBL | Hải xác nhận quá dài ở0; length9,50m suốt đoạn theo metadata | Nhóm xác nhận, chỉnh kích thước theo cụm điểm và kiểm cả đoạn; chưa tuyên bố đã xem20frame |
| Seq04/track90/4–11 | Hold | Không có điểm ở4/11, metadata0điểm/8frame | Phân biệt ngoàiFOV/che khuất/hộp thừa trước gán ghost hoặc LBL/MDL |
| Seq01/cam03/8–19 | Hold | Mẫu2track trùng tại8, residual proxy cao | Đối chiếu cách chiếu/proxy, không yêu cầu sửa nhận xét hoặc ngưỡng cho khớp |
| Seq03/cam05/0–9 | Hold | Track1/8 báo viền trùng tại0/10, proxy moving-static cao | Giữ bất đồng; chưa xác nhận sync/SNS/PRC hoặc toàn đoạn sạch |
| Seq03/track2/6–9 | Hold | Người xem không thấy đảo hướng5→6; nhãn yaw180độ | Phân biệt hướng nhãn và đối xứng cuboid trước xác nhận/bác bỏ yaw_flip |
| Seq03/track4,6/11→12 | Đề nghị Rework, LBL | CùngID dịch8,44m/0,1s; nối chéo chỉ0,06–0,10m; Hải không thấy đổi chỗ | Nhóm xét sửa liên tụcID và kiểm chuỗi11→19; chưa coiIDswap đã được quan sát; không tự sửa nhãn |

QC6 theo camera vẫn12Hold: các mẫu chưa đủ Release toàn camera. Các cờ ởcấp track không được nhân vào3camera; counts/root causes camera còn trống khi chưa xác nhận.

| Sequence | Camera | Trạng thái bao phủ | Điều kiện mở lại |
| --- | --- | --- | --- |
| sequence_01 | cam01 | Chưa có lượt camera ở audit QC; T1 được ghi riêng | T1 đã có mẫu frame0; chưa kiểm toàn camera. Track3/10–19 có đề nghị Rework LBL riêng, không quy thành lỗi camera. |
| sequence_01 | cam03 | 2 lượt camera trong audit; chưa kiểm toàn camera | Track2/8 frame8 báo trùng nhưng residual proxy cao; giải quyết bất đồng lớp chiếu/proxy trước khi xác nhận calibration. |
| sequence_01 | cam05 | Chưa có lượt camera ở audit QC; T1 được ghi riêng | T1 có mẫu frame0; chưa kiểm toàn camera. Không suy Release từ vài track. |
| sequence_02 | cam01 | Chưa có lượt camera ở audit QC; T1 được ghi riêng | Chưa có quan sát camera này trong QC hiện tại; kiểm bằng chứng trước Release hoặc quy nguyên nhân. |
| sequence_02 | cam03 | Chưa có lượt camera ở audit QC; T1 được ghi riêng | Chưa có quan sát camera này trong QC hiện tại; kiểm bằng chứng trước Release hoặc quy nguyên nhân. |
| sequence_02 | cam05 | Chưa có lượt camera ở audit QC; T1 được ghi riêng | Chưa có quan sát camera này trong QC hiện tại; kiểm bằng chứng trước Release hoặc quy nguyên nhân. |
| sequence_03 | cam01 | 2 lượt camera trong audit; chưa kiểm toàn camera | Hải không thấy đảo đầu–đuôi track2 ở5→6; nhãn có yaw180độ. Đối chiếu hướng nhãn/đối xứng trước kết luận; không mở thêm ảnh seq03. |
| sequence_03 | cam03 | Chưa có lượt camera ở audit QC; T1 được ghi riêng | Chưa có quan sát camera này trong QC hiện tại; kiểm bằng chứng trước Release hoặc quy nguyên nhân. |
| sequence_03 | cam05 | 8 lượt camera trong audit; chưa kiểm toàn camera | Hải báo viền track1/8 trùng ở0/10 và track4/6 không đổi chỗ ở11/12; proxy sync/speed còn bất đồng. Chưa xác nhận SNS/PRC/LBL hoặc Release toàn camera. |
| sequence_04 | cam01 | 2 lượt camera trong audit; chưa kiểm toàn camera | Track90 frame4/11 có box không có điểm mây; no_support đúng ở mẫu, chưa xác nhận ghost/FOV/che khuất hoặc LBL/MDL. |
| sequence_04 | cam03 | Chưa có lượt camera ở audit QC; T1 được ghi riêng | Chưa có quan sát camera này trong QC hiện tại; kiểm bằng chứng trước Release hoặc quy nguyên nhân. |
| sequence_04 | cam05 | 1 lượt camera trong audit; chưa kiểm toàn camera | Hải xác nhận track5 quá dài tại0; đề nghị Rework nhãn riêng track5/0–19 (LBL), khoảng từ metadata. Camera vẫn Hold vì chưa kiểm toàn camera/phê duyệt nhóm. |

## Đối chiếu số liệu mới

Đã rà đủ practice 01–04 (41 track/808 bản ghi), ghi nguyên văn quan sát và giữ 21/30 lượt audit. Có 5 cờ được xác nhận: size_drift, size_plausible, no_support và 2 implied_speed; 3 cờ calibration/sync/yaw giữ Hold. Hai cờ vận tốc được xác nhận bằng đứt quãng tọa độ theo ID nhãn, không đổi nhận xét của Hải thành đã nhìn thấy đổi ID. T3 đã khóa/push tại e28db0c; holdout đã chạy đúng một lần sau khi xác minh tag remote. Chi tiết ở holdout_summary.md.

Đề nghị Rework bổ sung ởtrack4/6 seq03 tại bước11→12 dựa phép nối chéo số liệu (practice_reconciliation.md), chưa có phê duyệt nhóm hoặc thay đổi nhãn. Bảng phạm vi track phía trên được cập nhật;3cờ sensor/yaw còn Hold. QC6 vẫn12Hold vì thiếu kiểm toàn camera, không nhân cờtrack vào3camera.

## Holdout sau khóa hợp lệ

T3 đã commit/push và gắn tag `lock-d27` tại `e28db0c`. Trước khi mở ZIP, nhánh và tag remote được xác minh cùng trỏ đúng commit; SHA-256 ngưỡng khớp bản khóa. Script gốc đã chạy holdout đúng một lần: 20 frame, 10 track/200 bản ghi, xuất 3 cờ tự động; checkpoint holdout đạt. Chưa quan sát CVAT holdout, không xác nhận đúng/sai hoặc nguyên nhân từ riêng kết quả script.

| Loại cờ holdout | Camera/track | Khoảng frame | Giá trị gốc | Xác nhận |
| --- | --- | --- | --- | --- |
| calib_step | cam01 | 12–19 | 0,75 độ quy đổi | Chưa kiểm CVAT |
| implied_speed | track3 | 14–15 | 95m/s | Chưa kiểm CVAT |
| implied_speed | track8 | 14–15 | 91m/s | Chưa kiểm CVAT |


Quyết định hiện tại cho seq05: Hold đúngcam01/12–19 đểkiểmcalibration vàđúngtrack3/8 tại14→15 đểkiểmquỹđạo, chưa gánnguyênnhânđãxácnhận. Cam03/cam05 cũngHold ởphạmvi chưa kiểmtoàncamera. QC6mới có15dòng; khôngsuy toànsequence hỏng hoặc sạch. Không sửa nhãn hoặc chạy lại holdout.
