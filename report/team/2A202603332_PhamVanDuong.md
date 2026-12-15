# Báo cáo cá nhân — Phạm Văn Dương (2A202603332)

> Bản nháp theo phân công và hồ sơ chung. Thành viên cần rà soát nội dung, bổ sung trải nghiệm riêng và xác nhận trước khi nộp. Không coi ví dụ do Hải quan sát là lượt xem trực tiếp của Dương; câu Exit ticket chưa được thành viên xác nhận.

## 1. Thông tin thành viên

- Họ tên: Phạm Văn Dương
- MSSV: 2A202603332
- Email: Chưa cung cấp.
- Bí danh và vai trò: P2 · Trưởng guideline, phụ trách ngưỡng và căn cứ định lượng.

## 2. Phần việc phụ trách và đóng góp cụ thể

- **Ngưỡng và căn cứ:** Hồ sơ ghi nhận em đã duyệt giữ nguyên bộ ngưỡng tại bc9bb04. `calib_deg=0.5` là tiêu chí cố định. `moving_px=6` nằm trên gap cực đại 4,482197px của 11 camera ngoài seq03/cam05; camera này vượt 6px trong 10frame. `size_cv=0.05` được dùng với hệ số hai trong rule: 40/41 track có độ lệch kích thước không quá 0,043520, còn seq01/track3 đạt 0,25. Các ngưỡng giữ nguyên sau khóa, không chọn lại bằng holdout.
- **Một cờ trong hồ sơ CVAT nhóm:** Seq04/track5 tại frame0 được Hải xác nhận hộp quá dài; nhãn length9,50m giữ ở frame0–19. Cờ `size_plausible` được xác nhận đúng và đề nghị Rework nhãn track này. Chưa có nhật ký Dương trực tiếp xem trường hợp đó; ví dụ được trích từ ghi nhận của Hải.
- **Trường hợp nhóm cập nhật kết luận:** Hai cờ vận tốc seq03/track4,6 ban đầu chưa chốt. Đối chiếu mới cho thấy nối cùng ID dịch khoảng 8,44m/0,1s, còn nối chéo chỉ 0,06–0,10m. Nhóm chuyển sang xác nhận đứt quãng nhãn. Đây là trường hợp cập nhật trong hồ sơ chung; chưa có ghi nhận một lần đổi ý riêng của thành viên.
- **Dấu hiệu phân biệt calibration và đồng bộ:** Cần cùng camera/frame, có số px của cả nhóm chậm và nhanh. Lệch ở cả hai nhóm gợi ý calibration; khoảng lệch tăng chủ yếu ở nhóm chạy gợi ý đồng bộ. Phân nhóm theo vận tốc nhãn chỉ là proxy, nên ba cờ calibration/sync/yaw còn bất đồng được giữ Hold.

## 3. Bằng chứng

- `ket-qua/thresholds.yaml`, `threshold_proposals.csv`: giá trị, lý do và xác nhận ngưỡng.
- `ket-qua/practice_track_evidence.csv`, `practice_camera_frame.csv`: phân bố 41track và 240dòng camera×frame.
- `ket-qua/practice_reconciliation.md`, `check_report.md`: đối chiếu mới, phạm vi xác nhận và giới hạn precision.
- Tag `lock-d27` tại e28db0c và `ket-qua/holdout_run_receipt.json`: giữ ngưỡng trước/sau một lần chạy holdout; ba cờ holdout chưa được kiểm CVAT.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Dấu hiệu phù hợp với lệch đồng bộ thời gian camera–LiDAR hơn là chỉ lệch calibration. Mã chấp nhận theo đề là `SNS` hoặc `PRC`. Nên kiểm độ lệch theo tốc độ trên nhiều xe cùng camera/frame; con số 10px của một xe chưa đủ xác định nguyên nhân chắc chắn.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Ngưỡng phải được chọn từ practice rồi cố định để holdout đánh giá khả năng áp dụng sang sequence mới. Nếu sửa theo kết quả sequence05 thì dữ liệu kiểm tra đã bị dùng để tinh chỉnh. Tag trỏ đúng commit giúp kiểm lại cấu hình và thời điểm khóa.
3. **Cờ `implied_speed` báo 80m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Có thể bị IDswap/ghép nhầm track, hoặc dữ liệu vị trí/thời gian không đúng làm vận tốc tính ra quá cao. Mở frame ngay sau bước nhảy và kiểm hộp của ID đó với vật/cụm điểm; đối chiếu frame trước đã mở hoặc thông tin vị trí trước. Nếu hộp bám vật khác thì nghi IDswap; nếu chưa thấy đổi vật thì cần kiểm timestamp và tọa độ. Không dùng một ảnh để khẳng định chắc lỗi thời gian hoặc danh tính.
