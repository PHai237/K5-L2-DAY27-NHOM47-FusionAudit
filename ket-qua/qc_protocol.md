# Quy trình QC · vai Hạ · bản Codex hỗ trợ

Hạ/nhóm chưa xác nhận kết luận. `qc6.csv` chuẩn bị 12 camera×sequence practice: `chua_kiem`, Hold, có điều kiện mở lại. Đây là trạng thái quản lý chờ kiểm, không xác nhận camera hỏng, không coi T5 hoàn tất. Không thêm sequence 05. Số confirmed/false để trống vì chưa chạy T3 hoặc xác nhận bằng mắt; không điền 0 giả.

## Mã nguyên nhân theo đề

| Mã | Dùng khi đã có bằng chứng | Chưa đủ để suy ra mã |
| --- | --- | --- |
| LBL | Nhãn cuboid/ID sai vị trí, kích thước, hướng hoặc vật; ghost chấp nhận LBL/MDL | CV/yaw/vận tốc lớn chỉ là gợi ý |
| MDL | Box ma tiền gán mô hình hoặc trường hợp ghost đề chấp nhận MDL | Không quy mọi lệch hình chiếu thành detector sai; detection 2D trong kit là mô phỏng |
| SNS | Calibration lệch; sync cũng chấp nhận SNS | Cần so xe đỗ/chạy, ảnh và điểm để tách lỗi nhãn khỏi sensor |
| PRC | Sync do xử lý/quy trình; thiếu calibration, nối track qua khoảng mất dữ liệu hoặc quy trình có bằng chứng | Chưa quan sát không tự chứng minh dữ liệu có lỗi PRC |

Calibration thường SNS; sync SNS/PRC; ghost LBL/MDL; lỗi cuboid/ID khác LBL theo RUBRIC. Không có gold và không suy bản sạch từ nguồn khác.

## Release / Hold / Rework

- Release: số đo trong ngưỡng đã duyệt, mẫu kiểm thực tế không thấy lỗi và đủ bằng chứng đúng đơn vị. Không Release chỉ vì file cờ rỗng.
- Hold: dấu hiệu chưa rõ hoặc chưa kiểm; ghi rõ cần kiểm gì. `chua_kiem` để root cause trống. Hold hiện tại chỉ thể hiện thiếu xác nhận.
- Rework: lỗi đã xác nhận, chỉ đúng camera/track/đoạn nhỏ nhất, có mã gốc và điều kiện kiểm lại. Không chọn từ bất thường số học đơn lẻ.

Không nhân lỗi một track thành lỗi cả ba camera; lỗi cam03 từ một frame không đồng nghĩa cả sequence hỏng. QC6 là bảng camera×sequence, chi tiết phạm vi ghi decision/evidence.

## Kết quả tự động và phần bắt buộc quan sát

`qc_evidence_status.csv` có 8 mục đo thật, tất cả manual pending. `practice_camera_frame.csv` có 240 dòng, `practice_track_evidence.csv` có 41 dòng; chưa phải cờ confirmed.

Sau T1 và nhóm duyệt T2, chạy T3. Với mỗi luật xem ≥3 cờ hoặc tất cả nếu ít hơn trong quỹ 30/10/3. Chỉ điền checked/correct sau quan sát thật; Hùng giữ sổ duy nhất. Precision ghi đúng/đã xem; chưa xem thì ghi chưa đo, không 0% hoặc 0/0.

Mỗi cờ confirmed phải trỏ audit thật; mỗi kết luận trỏ cờ/số liệu; root cause khớp bằng chứng; mọi Hold/Rework có điều kiện. Chưa kiểm giữ `chua_kiem`; số cờ để trống. Giữ riêng đề xuất threshold và file áp dụng.

Header QC6 giữ đúng template. Kiểm cấu trúc riêng bằng `check_qc6` của labkit không phải qua submit. T1 còn thiếu quan sát, T2 chưa duyệt, T3 chưa chạy, T4 bị khóa; báo cáo cá nhân và PDF cuối chưa hoàn tất.
