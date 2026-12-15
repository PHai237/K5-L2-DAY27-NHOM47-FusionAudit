# Báo cáo cá nhân — Lê Trần Phi Hùng (2A202603353)

> Bản nháp theo phần được phân công và nhật ký chung. Thành viên cần đọc, chỉnh và xác nhận trước khi nộp. Không coi vai giữ sổ là người trực tiếp quan sát mọi cảnh; các câu Exit ticket chưa được thành viên xác nhận.

## 1. Thông tin thành viên

- Họ tên: Lê Trần Phi Hùng
- MSSV: 2A202603353
- Email: Chưa cung cấp.
- Bí danh và vai trò: P4 · Trưởng nhật ký kiêm điều phối, phụ trách audit, ngân sách, báo cáo và slide.

## 2. Phần việc phụ trách và đóng góp cụ thể

- **Ngưỡng và căn cứ:** Phần em được phân công là theo dõi đúng checkpoint, quỹ lượt xem và bằng chứng nộp bài, không nhận là người chọn mọi ngưỡng. Bộ ngưỡng do Dương duyệt và khóa tại e28db0c. Audit hiện21/30lượt: seq01=8,seq03=10,seq04=3; tối đa3/track, còn9lượt nếu nhóm thực sự kiểm thêm.
- **Một cờ trong hồ sơ CVAT nhóm:** Seq01/track3 ở frame9→10 được Hải báo hộp quá dài; nhãn tăng length25%, xác nhận `size_drift`. Nhật ký giữ loại lượt LiDAR và để trống camera, không ghi thành đã xem ảnh. Chưa có ghi nhận Hùng trực tiếp xem cờ này; người xem được lưu là P1.
- **Trường hợp nhóm cập nhật kết luận:** Sau sáu lượt LiDAR seq01, Hải báo xem thêm cam03/frame8 cho track2/8 và cả hai trùng. Sổ bổ sung đúng hai lượt camera, không đổi sáu lượt LiDAR thành camera. Calibration vẫn Hold vì residual proxy cao; sau phiếu13mục, tổng audit là21. Đây là diễn biến nhật ký thực tế của nhóm, không phải trải nghiệm quan sát riêng được gán cho người giữ sổ.
- **Dấu hiệu phân biệt calibration và đồng bộ:** Nhật ký cần đủ cùng camera/frame và phân nhóm chậm/nhanh để so số px. Hai nhóm cùng lệch gợi ý calibration; nhóm chậm khớp nhưng nhóm chạy lệch gợi ý sync. Dòng audit phải giữ đúng điều người xem thấy, kể cả khi khác số liệu script.

## 3. Bằng chứng

- `ket-qua/audit_log.csv`:21dòng, gồm6LiDAR-only,2camera-only và13cảhai; người quan sát hiện có là Hải/P1.
- `ket-qua/technical_activity.csv`, `task_status.csv`: các thao tác thực tế và checkpoint.
- `ket-qua/lock_d27_receipt.json`, `holdout_run_receipt.json`: khóa remote trước mở ZIP, một lần chạy holdout với3cờ, không thêm lượt audit tự động.
- `report/team/group_report.md`, `ket-qua/present.pdf`: tổng hợp nhóm và5slide số liệu thật. Chưa có cờ sai chắc chắn, phê duyệt QC hoặc bằng chứng từng người đã nộp LMS để ghi thay.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Có khả năng lệch đồng bộ thời gian giữa camera và LiDAR; mã theo đề là `SNS` hoặc `PRC`. Nhật ký cần ghi camera/frame,track và hình chiếu thực tế, không chỉ chép 10px từ script. Kiểm thêm các đối tượng cùng cảnh trước khi xác nhận nguyên nhân.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Khóa giúp giữ holdout độc lập với quá trình chọn ngưỡng và lưu được bộ cấu hình đã dùng. Cần xác minh tag/commit remote trước khi mở dữ liệu, chạy đúng một lần và giữ ngưỡng. Không tạo tag sau khi đã xem kết quả hoặc dời tag để che lần chạy trước.
3. **Cờ `implied_speed` báo 80m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Hai khả năng là nối nhầm ID hoặc sai tọa độ/timestamp. Dành một lượt cho frame ngay sau bước nhảy, ghi đúng track và kiểm hộp đang bám vật nào; so với frame trước đã có/đã mở, vì xem lại được miễn lượt. Nếu hộp theo vật khác thì nghi IDswap; nếu chưa thấy đổi vật thì kiểm tiếp thời gian/vị trí bằng số liệu. Ghi finding thật và Hold nếu một lượt chưa đủ phân biệt, không tạo lượt xem giả trong sổ.
