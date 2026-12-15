# Việc T3 còn lại trên seq01 · cam03

> Cập nhật mới nhất 2026-12-15T16:42:23+07:00: Hải đã xem ảnh cam03/frame8 của track2/8, cả hai trùng. Audit hiện8dòng (6LiDAR+2camera); hai track đã3/3lượt bảo thủ. Không cần mở lại để ghi nhận trùng lần nữa. calib_step checked=yes,correct trống vì còn bất đồng proxy/toàn đoạn. Còn13lượt dự kiến seq03/04; chưa mở holdout/tag/commit/push.


## Đã ghi nhận, không cần làm lại

Hải chỉ xem LiDAR Top/Side/Front: track2/8 ở7→8 và track3 ở9→10. Có6dòng audit, cột cam trống, được tính bảo thủ vào quỹ; không ghi thành ảnh cam01/cam03 đã được xem.

Track3: length4,352→5,440m (+25%), w/h không đổi. Hải thấy box quá dài ởframe10. Cờ size_drift đã checked=yes,correct=yes; đề nghị Rework đúng track/đoạn trong decision.md, chưa sửa nhãn. Không cần tìm lại lỗi này để tạo thêm lượt.

## Bây giờ chỉ xem ảnh cam03 tại frame8

Mở [task114/job103/frame8](http://localhost:8080/tasks/114/jobs/103?frame=8). Giữ frame8, trong khung ảnh nền đường/trời chọn đúng cam03.jpg.

1. Chọn track2; so viền cuboid chiếu với khối màu có sẵn trong ảnh. Ghi trùng, lệch sang đâu hoặc chưa rõ.
2. Chọn track8; làm đúng phép so trên cùng ảnh cam03/frame8. Ghi riêng kết quả.

Không dùng hình Top/Side/Front hoặc điểm mây ngoài hộp để trả lời câu hỏi này. Nếu không thấy đường viền chiếu tách khỏi khối màu, ghi chưa rõ, không đoán.

```text
seq01 | frame8 | track2 | ảnh cam03: trùng / lệch sang... / chưa rõ
seq01 | frame8 | track8 | ảnh cam03: trùng / lệch sang... / chưa rõ
```

Nếu có thể mô tả hai viền lệch giống hay khác nhau thì ghi thêm; không bắt buộc tự đo pixel hoặc chọn mã nguyên nhân. Frame7 chưa có nhận xét ảnh camera; không tuyên bố đã quan sát mốc bắt đầu chỉ từ số đo script.

## Ngân sách

Đã ghi bảo thủ6lượt LiDAR, seq01=6/10, track2/8/3 mỗi track2/3. Hai lượt camera đề nghị đưa seq01 lên8/10 và track2/8 lên3/3. Không tự thêm frame7/camera khác cho hai track khi chưa điều chỉnh kế hoạch. Xem lại ảnh đã mở không tốn lượt mới theo đề; không mặc định ảnh chưa mở là đã mở.

T1/frame0 vẫn là lượt làm quen miễn quỹ. Chưa có tag, holdout, commit hoặc push. Cờ calibration vẫn để checked/correct trống tới khi có bằng chứng ảnh phù hợp.
