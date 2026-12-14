# Quyết định bàn giao · Day 27

| Sequence | Đơn vị (camera/track/đoạn) | Quyết định | Con số làm bằng chứng | Điều kiện |
| --- | --- | --- | --- | --- |
| 01 | cam01 | Hold | Có 20 dòng camera-frame, chưa quan sát | Hoàn tất T1, duyệt T2 và kiểm cờ T3 với audit thật |
| 01 | cam03 | Hold | >0.5° quy đổi 12 frame 8–19, chưa xác nhận nguyên nhân | So xe đỗ/chạy và điểm cùng camera/frame, kiểm cờ sau T2 |
| 01 | cam05 | Hold | Có 20 dòng camera-frame, chưa quan sát | Hoàn tất T1, duyệt T2 và kiểm đủ mẫu cờ T3 |
| 02 | cam01 | Hold | Có 20 dòng camera-frame, chưa quan sát | Không gọi sạch trước khi kiểm đủ mẫu và bằng chứng |
| 02 | cam03 | Hold | Có 20 dòng camera-frame, chưa quan sát | Không gọi sạch trước khi kiểm đủ mẫu và bằng chứng |
| 02 | cam05 | Hold | Có 20 dòng camera-frame, chưa quan sát | Không gọi sạch trước khi kiểm đủ mẫu và bằng chứng |
| 03 | cam01 | Hold | Có 20 dòng camera-frame, chưa quan sát | Kiểm nghi vấn track2/4/6, chưa quy lỗi cho camera |
| 03 | cam03 | Hold | Có 20 dòng camera-frame, chưa quan sát | Kiểm nghi vấn track2/4/6, chưa quy lỗi cho camera |
| 03 | cam05 | Hold | Gap proxy >6 px 10 frame 0–9, chưa xác nhận sync | So xe đỗ/chạy cùng camera/frame, kiểm nhãn và đồng bộ |
| 04 | cam01 | Hold | Có 20 dòng camera-frame, chưa quan sát | Kiểm track5/90 trong vùng nhìn thấy, chưa quy lỗi camera |
| 04 | cam03 | Hold | Có 20 dòng camera-frame, chưa quan sát | Kiểm track5/90 trong vùng nhìn thấy, chưa quy lỗi camera |
| 04 | cam05 | Hold | Có 20 dòng camera-frame, chưa quan sát | Kiểm track5/90 trong vùng nhìn thấy, chưa quy lỗi camera |

Mã nguyên nhân: `LBL` (người gán nhãn; box ma chấp nhận cả `MDL`), `MDL` (mô hình tiền gán nhãn / box ma), `SNS` (cảm biến/calib; đồng bộ chấp nhận cả `PRC`), `PRC` (quy trình/xử lý dữ liệu; đồng bộ chấp nhận cả `SNS`).
Hold: ghi rõ cần kiểm gì thêm.

Codex chuẩn bị cho vai Hạ; chưa có quyết định bàn giao được nhóm xác nhận. Các Hold là quản lý chờ kiểm (`chua_kiem`), không phải kết luận dữ liệu lỗi hay hoàn tất T5. Số cờ đúng/sai và mã gốc chưa được đo/xác nhận. Không có sequence05. Không tự nhân nghi vấn một track thành Rework mọi camera. Khi có quan sát thật, thu hẹp phạm vi camera/track/đoạn theo evidence và ghi người xác nhận. Xem `qc_protocol.md` và `qc_evidence_status.csv`.
