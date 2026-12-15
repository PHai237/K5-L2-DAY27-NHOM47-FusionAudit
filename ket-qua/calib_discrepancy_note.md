# Cam03 seq01/frame8 · Đối chiếu chưa thống nhất

Phụ trách số liệu: Hải; guideline: Dương; QC: Hạ; tổng hợp: Hùng. Quyết định hiện tại: **Hold**, chưa xác nhận mã SNS/PRC.

## Bằng chứng hiện có

- Hải đã xem ảnh cam03/frame8 cho track2 vàtrack8, báo cả hai trùng khối mô phỏng. Ghi nhận thật tại t3_cam03_frame8_observation.json; audit_log.csv dòng8–9. Chưa đo độ lệch pixel trên UI, chưa kết luận mọi frame8–19.
- Script gốc so tâm cuboid chiếu với detection2D mô phỏng gần nhất: track2 có15,786600px,track8 có18,302155px ởframe8. Ởframe7, tương ứng0,793853/3,837003px. Các giá trị này không phải số đo trực tiếp của người học trên ảnh JPG.
- Calibration cam03/frame8 trong ZIP khớp sidecar tạo từ calib_log gốc. Kiểm tiếp metadata thật đang lưu trong task114 qua giao dịch PostgreSQL READ ONLY rồi rollback: intrinsic/extrinsic đều sai khác tối đa0. Biên nhận cam03_stored_calibration_check.json. Không đọc ảnh, sửa DB, đổi calibration hoặc sửa script.
- Annotation task114 trước đó đã được đối chiếu đầy đủ200cuboid với chuyển đổi gốc, sai khác tọa độ tối đa0. Biên nhận seq01_import_verification.json.

## Còn chưa xác minh

Chưa xác minh độc lập trên UI việc lớp viền cuboid đang được phân biệt rõ với khối màu có sẵn trong JPG, cũng như toàn bộ đoạn8–19. Không lấy residual proxy làm bằng chứng phủ nhận quan sát người xem; không lấy một mẫu trùng để khẳng định cả đoạn sạch.

Không đổi ngưỡng, gán cờ sai hoặc sửa nhãn/calibration để làm hai nguồn đồng ý. Cờ giữ checked=yes (đã xem mẫu), correct trống (chưa chốt). Tiếp tục kiểm các cờ độc lập khác. Track2/8 đã dùng3/3lượt bảo thủ trong sổ; mọi ảnh mới cần điều chỉnh ngân sách trước, ảnh đã mở được xem lại theo quy định.

## Nội dung có thể hỏi coach khi nhóm cần chốt

“NHOM47 dùng practice seq01. Tại cam03/frame8, người xem báo hình chiếu track2/8 trùng khối mô phỏng, nhưng bộ kiểm cho residual tới detection2D mô phỏng15,79/18,30px. Metadata calibration lưu ởtask114 khớp ZIP/calib_log, sai khác0. Nhóm đang giữ Hold, chưa sửa ngưỡng/nhãn. Nhóm nên đối chiếu nguồn nào để xác nhận cờ đoạn8–19 trong bộ synthetic này?”

Đây là nội dung chuẩn bị, chưa gửi cho coach và chưa có câu trả lời mới.
