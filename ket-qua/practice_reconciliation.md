# Đối chiếu số liệu practice và quan sát

Phụ trách số liệu: Hải; guideline: Dương; QC: Hạ; tổng hợp: Hùng. Chạy lại bằng:

```powershell
.\.venv\Scripts\python.exe -X utf8 ket-qua/reconcile_practice.py
```

Chỉ đọc JSON practice01/03/04 và dùng hàm geometry gốc; không đọc ảnh, điểm mây, ZIP hoặc holdout. SHA-256 của đầu vào không đổi. Có30dòng số liệu trong practice_reconciliation.csv và biên nhận riêng.

## Hai cờ implied_speed

| ID nhãn | Khoảng thời gian11→12 | Dịch cùng ID | Vận tốc cùng ID | Tới vị trí ID còn lại ở12 |
| --- | ---: | ---: | ---: | ---: |
| 4 | 0,1s | 8,445827m | 84,458270m/s | 0,099048m |
| 6 | 0,1s | 8,444385m | 84,443851m/s | 0,061242m |

Hai phép nối chéo tương ứng0,990481 và0,612415m/s. Cùng ID nhãn nhảy xa trong khi đổi ghép sang ID kia cho bước rất nhỏ: đây là bằng chứng số liệu mạnh cho sai liên tục ID, phù hợp giả thuyết IDswap. Không có gold để chứng nhận danh tính vật thật; không ghi rằng Hải quan sát thấy đổi ID. Nhận xét “không đổi” vẫn giữ nguyên trong JSON gốc.

Cập nhật correct=yes cho2cờ implied_speed ở phạm vi đứt quãng quỹ đạo theo nhãn. Mã kỹ thuật LBL theo rubric; đề nghị Rework đúng track4/6 tại11→12 và kiểm chuỗi nối tiếp, chưa tự đổi ID hoặc sửa nhãn. Trước đây thiếu đối chiếu chéo nên để trống; kết luận đổi sau phép đo mới, không phải chỉ vì chạy lại cùng luật ngưỡng.

## Tại sao không thấy yaw lật

Track2 có bước yaw180độ trong nhãn5→6. Thí nghiệm giữ nguyên tâm/kích thước tại6 rồi cộngpi vào yaw: sai khác tập8đỉnh dưới1e-10m (sai số máy). Vì cuboid đối xứng, đường bao không chứng minh đầu–đuôi. Đây là kiểm hình học cùng một pose, không phải khẳng định vật không di chuyển giữa5/6. Giữ nhận xét không thấy đảo hướng và cờyaw Hold; chưa xác nhận lỗi hướng vật thật.

## Calibration và sync còn Hold

| Sequence/camera/frame | Trung vị nhóm chậm | Trung vị nhóm nhanh |
| --- | ---: | ---: |
| 01/cam03/7 | 1,464297px | 3,491795px |
| 01/cam03/8 | 19,093251px | 22,168072px |
| 03/cam05/0 | 1,562398px | 14,975629px |
| 03/cam05/10 | 2,168347px | 6,254549px |

Đây là residual tới detection2D mô phỏng gần nhất, nhóm chậm/nhanh suy từ nhãn, không phải phép đo pixel bằng mắt. Hải báo mẫu hình chiếu trùng; metadata import/calibration khớp nguồn. Chưa giải quyết được bất đồng hoặc chứng minh toàn đoạn sạch. Giữ Hold; không sửa ngưỡng/nhận xét để làm hai nguồn trùng nhau. Không có cờ sai chắc chắn để điền vào slide.
