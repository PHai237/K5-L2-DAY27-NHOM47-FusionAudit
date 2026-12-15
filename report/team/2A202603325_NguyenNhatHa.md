# Báo cáo cá nhân — Nguyễn Nhật Hạ (2A202603325)

> Bản nháp theo phân công và bằng chứng chung, chưa phải phê duyệt QC của Hạ. Thành viên cần đọc, bổ sung trải nghiệm riêng và xác nhận trước khi nộp. Các ví dụ CVAT bên dưới do Hải quan sát; câu Exit ticket là nội dung soạn để rà soát.

## 1. Thông tin thành viên

- Họ tên: Nguyễn Nhật Hạ
- MSSV: 2A202603325
- Email: hgnguyen47347714@gmail.com
- Bí danh và vai trò: P3 · Trưởng QC, phụ trách QC6, nguyên nhân và điều kiện bàn giao.

## 2. Phần việc phụ trách và đóng góp cụ thể

- **Ngưỡng và căn cứ:** Phần được phân công của em là kiểm kết luận có phù hợp bằng chứng và ngưỡng nhóm đã duyệt. Với `min_points=10`, `no_support_frames=3`, track90 seq04 có 0điểm hỗ trợ sau lọc sàn trong 8frame4–11, trong khi 40track còn lại có ít nhất 336điểm theo phép đo practice. Thiếu điểm là dấu hiệu cần kiểm, chưa tự chứng minh box ma.
- **Một cờ trong hồ sơ CVAT nhóm:** Hải thấy track90 có hộp nhưng không có điểm mây ở frame4 và11; cam01 chỉ được báo thấybox. `no_support` đúng ở phạm vi thiếu hỗ trợ, nhưng ghost/FOV/che khuất và nguyên nhân LBL/MDL còn Hold. Chưa có nhật ký Hạ trực tiếp quan sát trường hợp này.
- **Trường hợp nhóm cập nhật kết luận:** Với seq04/track5, ghi nhận ban đầu chỉ mô tả điểm ngoài đầu/nóc, chưa đủ kết luận chiều dài sai. Khi Hải bổ sung “box quá dài thật”, kết hợp length9,50m của nhãn, nhóm xác nhận `size_plausible` và đề nghị Rework đúng track/đoạn. Đây là thay đổi trong hồ sơ chung, không ghi thành một lần đổi ý cá nhân chưa được xác nhận.
- **Dấu hiệu phân biệt calibration và đồng bộ:** So cả nhóm chậm và nhanh trong cùng camera/frame để tránh gán mọi lệch thành lỗi nhãn. Cả hai nhóm lệch là gợi ý calibration; chỉ nhóm chạy lệch nhiều hơn là gợi ý sync. Cần giữ Hold nếu ảnh và residual proxy chưa thống nhất.

## 3. Bằng chứng

- `ket-qua/qc6.csv`: 15dòng camera×sequence, đều Hold với điều kiện mở lại.
- `ket-qua/qc_evidence_status.csv`, `decision.md`: phạm vi cờ, quan sát, nguyên nhân và các đề nghị Rework.
- `ket-qua/t3_qc_clarification.json`: lời bổ sung của Hải, gồm xác nhận boxtrack5 quá dài.
- `ket-qua/check_report.md`, `flags_holdout.csv`: practice5cờ đúng/3Hold; holdout3cờ tự động chưa kiểm CVAT. Không nhân lỗi một track thành lỗi cả3camera; chưa có phê duyệt QC cả nhóm.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Nghi lệch đồng bộ camera–LiDAR, có thể dùng `SNS` hoặc `PRC` theo rubric. Trước khi gán nguyên nhân, kiểm cùng camera/thời điểm và thêm mẫu xe chậm/nhanh để loại trừ hộp sai hoặc đối sánh nhầm. Nếu bằng chứng chưa thống nhất thì Hold đúng camera/đoạn thay vì kết luận cả sequence lỗi.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Để quyết định ngưỡng không bị ảnh hưởng bởi kết quả holdout. Commit/tag lưu bộ ngưỡng cố định và bằng chứng trước kiểm tra, giúp đối chiếu lại kết quả. Không sửa sau khi xem sequence05 hoặc chạy lại để tìm kết quả đẹp hơn.
3. **Cờ `implied_speed` báo 80m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Có thể nối nhầm ID giữa hai đối tượng, hoặc tọa độ/timestamp bị sai. Chọn frame ngay sau bước nhảy, kiểm hộp/ID đang bám vật nào và so với frame trước đã có. Hộp bám sang vật khác ủng hộ lỗi ID; nếu chưa có bằng chứng đổi vật thì rà thời gian và vị trí trước khi chốt. Một lượt xem chỉ hỗ trợ phân biệt; không đủ thì giữ Hold và nêu cần kiểm gì.
