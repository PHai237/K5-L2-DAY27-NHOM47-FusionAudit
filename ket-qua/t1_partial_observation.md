# Ghi nhận T1 · Hải

## Kết quả mới nhất, dùng thay phần còn thiếu trước đây

Task114/job103, sequence01, frame0. Hải gửi ghi nhận:

| Track | LiDAR/cuboid | cam01 | cam03 | cam05 |
| --- | --- | --- | --- | --- |
| 1 | Ghi nhận trước: điểm vượt nóc/bên phải; chưa đo mức vượt | Trùng | Chưa rõ | Trùng |
| 7 | Lệch điểm mây ở Top và Side | Trùng | Trùng | Trùng |

Track1/7 là hai đại diện nhóm tốc độ thấp/cao từ nhãn (khoảng0,580/13,055m/s); nguồn phân nhóm khác với nguồn quan sát camera/LiDAR. Không tuyên bố đã thấy chuyển động trong một ảnh tĩnh. Giữ “chưa rõ” ở track1/cam03, không tự đổi thành “trùng” hoặc “ngoài FOV”. Chưa xác nhận mã nguyên nhân hoặc cờ T3. Dữ liệu máy đọc: [t1_observation.json](t1_observation.json).

Lượt làm quen T1 tại frame0 miễn quỹ theo đề. Không tự thêm audit tính quỹ hoặc checked/correct từ lượt này. TEAM đã được cập nhật theo ghi nhận; các phần bên dưới là lịch sử trước ghi nhận mới nhất, không phải trạng thái còn thiếu hiện tại.

---

# Lịch sử trao đổi T1 · Hải

Phạm vi: sequence01, task114/job103, frame0. Nội dung dưới đây lấy từ phản hồi trực tiếp của Hải, chưa phải kết luận QC cuối.

## Nội dung được báo lại

> nằm ở frame 0 sao biết track xe nào đang đỗ hay chạy? cả 10 xe toàn không bắt hết điểm, có xe thiếu điểm trên nóc, có xe ở các cạnh xung quanh thiếu

Khi hỏi rõ điểm ở ngoài cuboid hay bề mặt không có điểm, Hải xác nhận:

> Có điểm mây nằm ngoài cuboid

Diễn đạt thống nhất: ở frame0, người xem báo có điểm mây vượt cuboid tại nóc/cạnh xe. Mô tả áp dụng cho10xe theo phản hồi; chưa có danh sách track và độ vượt của từng xe để kiểm riêng. Không diễn giải thành thiếu điểm mây, không tự quy các điểm trên nóc thành điểm mặt đường.

## Ghi nhận tiếp theo cho track1

Hải gửi:

> track id 1
> cam01: lệch điểm mây nóc và bên phải xe
> cam03: không thấy
> cam05: lệch điểm mây nóc, ủa mà làm gì có xe trong cam? điểm mây cũng chả có, sao mà biết được?

Đã ghi nhận mô tả theo đúng tên khung người xem cung cấp. Khi hỏi rõ nội dung khung, Hải trả lời:

> đơn giản là thấy đường xám trời xanh, và các box khác màu nhau tượng trưng cho xe, còn lại hết rồi, chỉ có đúng box, chả có gì nữa

Mô tả này phù hợp ảnh context camera của synthetic kit: khối màu là đối tượng mô phỏng đã vẽ trong JPG. Không có xe thật chi tiết hoặc lớp điểm LiDAR trong ảnh. Cần phân biệt khối màu nền ảnh với viền cuboid do CVAT chiếu lên; chưa xác nhận hai lớp khớp/lệch. Các mô tả điểm mây vượt hộp không được tự chuyển thành kết luận hình chiếu lệch trên ảnh.

Track1 không thấy ở cam03 phù hợp với phép chiếu số liệu ngoài trường nhìn đã đo. Phần cam01/cam05 còn chờ nhận xét riêng về viền hộp chiếu so với khối màu nền ảnh.

## Còn chưa xác nhận

- Track xe đỗ/chạy: chưa xác định được từ một frame tĩnh. Tốc độ suy từ chuỗi nhãn chỉ là gợi ý: track1–6 có trung vị0,36–0,58m/s; track7–10 có6,77–13,36m/s theo track_health_01.csv. Không ghi các nhóm này thành quan sát chuyển động đã xác nhận.
- cam01/cam03/cam05: đã nhận mô tả track1 và xác nhận loại ảnh mô phỏng như trên; chưa xác nhận viền cuboid/đối tượng mô phỏng khớp/lệch ở đâu.
- Chưa có độ vượt từng track, mã nguyên nhân LBL/MDL/SNS/PRC hoặc kết luận đúng/sai cho cờ.

Số đo đã có cho riêng track1/frame0 ở practice_review.md không đại diện cả10xe. Việc có điểm ngoài biên nghiêm ngặt chưa đủ kết luận mức độ lỗi của mọi hộp.

## Trạng thái

Đã bổ sung nhận xét LiDAR/cuboid vào mục T1 của TEAM. Hai mục xe đỗ/chạy còn chờ, nên checkpoint T1 chưa hoàn tất. Đây là lượt làm quen frame0 theo đề, không tự thêm vào audit tính quỹ; chưa điền checked/correct hoặc xác nhận QC.

Nếu cần xem thêm frame để kiểm chuyển động, phải thống nhất cách ghi ngân sách/audit trước; không tự mở rộng lượt miễn quỹ frame0 sang các frame khác. Chưa commit/push.
