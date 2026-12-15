# Phân tích dữ liệu practice · NHOM47

> Trạngtháihiệntại sauT4: T3 đã commit/push và gắn tag `lock-d27` tại `e28db0c`. Trước khi mở ZIP, nhánh và tag remote được xác minh cùng trỏ đúng commit; SHA-256 ngưỡng khớp bản khóa. Script gốc đã chạy holdout đúng một lần: 20 frame, 10 track/200 bản ghi, xuất 3 cờ tự động; checkpoint holdout đạt. Chưa quan sát CVAT holdout, không xác nhận đúng/sai hoặc nguyên nhân từ riêng kết quả script. QC6có15Hold;chi tiếtmới ởholdout_summary.md vàpost_holdout_status.md. Những đoạnchuẩnbị/chưa-khóa bên dưới làlịch sử,mốcảnh/quan sátkhôngđổi.


Phụ trách số liệu và script: **Hải**. Phụ trách ngưỡng: **Dương**. Phụ trách QC: **Hạ**. Tổng hợp hồ sơ: **Hùng**.

Bản tổng hợp gồm số đo từ dữ liệu practice và kết quả script gốc. Các cờ chưa được xác nhận đúng/sai; chưa có kết luận Release/Rework cuối.

## Đặc điểm dữ liệu

Ảnh practice thực sự là các khối màu trên nền đường/trời, không có chi tiết xe thật để nhận biết đầu–đuôi. Hai ảnh PandaSet trong README là minh họa riêng. Vì vậy không thể xác nhận hướng mũi xe chỉ từ hình dáng khối màu; một cuboid quay 180° còn có cùng hình học bao ngoài. Cần phân biệt dấu hiệu thay đổi yaw trong nhãn với kết luận về hướng xe thực tế.

Job này dùng để đối chiếu ba nguồn: hình xe trong ảnh, cụm điểm LiDAR và cuboid nhãn. Khi hộp chiếu lệch trên ảnh, cần kiểm có phải calibration/đồng bộ thay vì kéo nhãn cho vừa ảnh. Bài không yêu cầu sửa cuboid ở T1.

## Điểm lòi trên nóc/đầu xe

Đã khảo sát trường hợp **track_id=1, frame0** để đo độ vượt của điểm mây so với hộp. Kết quả không tự động áp dụng cho track khác.

Phép đo lấy frame0, đổi điểm sang trục cục bộ của cuboid; chọn vùng x/y trong nửa kích thước hộp cộng 0,35 m, z từ đáy hộp +0,2 m đến nóc +0,35 m. Đây là vùng lân cận để khảo sát, không có nhãn chuẩn về điểm thuộc xe.

| Đại lượng track1/frame0 | Kết quả thật |
| --- | ---: |
| Điểm trong vùng khảo sát sau lọc gần sàn | 371 |
| Nằm trong cuboid nghiêm ngặt, không thêm biên | 140 |
| Ngoài cuboid nghiêm ngặt | 231 |
| Vượt mặt trên | 76 điểm, tối đa 0,010487 m ≈ 1,05 cm |
| Vượt mặt +x cục bộ | 67 điểm, tối đa 0,003445 m ≈ 3,45 mm |
| Nằm trong hộp khi dùng biên 0,1 m như hàm points_in_box gốc | 371/371 |

Có điểm lòi ra là quan sát hợp lý; độ vượt đo được trong trường hợp này nhỏ. Không đủ căn cứ kết luận lỗi nhãn lớn hoặc gán nguyên nhân gốc. Không diễn giải toàn bộ 231 điểm ngoài biên nghiêm ngặt thành 231 điểm lỗi. “Mặt +x” là mô tả hình học, không phải xác nhận mũi xe từ ảnh.

## Track1 không có trên cả ba camera

| Camera, frame0 | Kết quả tính bằng geometry gốc cho track1 |
| --- | --- |
| cam01 | Hộp chiếu nằm trong ảnh; residual tới detection gần nhất ≈ 0,961 px |
| cam03 | Ngoài ảnh: khoảng u chiếu 2272–4036 px, trong khi ảnh rộng 1920 px |
| cam05 | Hộp chiếu nằm trong ảnh; residual tới detection gần nhất ≈ 1,368 px |

Track1 không xuất hiện trên cả ba camera. Không thấy xe trên camera nằm ngoài trường nhìn không tự động là lỗi. Residual là proxy với detection 2D mô phỏng có nhiễu, không phải số pixel do người học đo trên CVAT hoặc chứng nhận hình chiếu UI.

Track1 có tốc độ trung vị suy từ nhãn ≈0,580 m/s, track7 ≈13,055 m/s. Đây là gợi ý nhóm tốc độ thấp/cao, không phải xác nhận xe đỗ/chạy từ mắt người tại một frame.

## Kết quả bộ kiểm gốc, chưa xác nhận

| Sequence | Số cờ | Nội dung |
| --- | ---: | --- |
| 01 | 2 | calib_step cam03 frame8–19, residual quy đổi 1,10°; size_drift track3 frame10–19, 25% |
| 02 | 0 | Không có cờ theo ngưỡng hiện tại; chưa chứng minh sequence sạch |
| 03 | 4 | moving_only cam05 frame0–9, 9,7 px; yaw_flip track2 frame6–9; implied_speed track4 và track6 frame11–12, 84 m/s |
| 04 | 2 | size_plausible track5 frame0–19, dài9,50 m; no_support track90 frame4–11, <10 điểm |

Tổng **8 cờ**, size_drift track3 đã checked=yes/correct=yes theo quan sát LiDAR của Hải;7cờ còn chờ. Quy tắc đăng ký size_drift có thể xuất loại cờ yaw_flip; không phải thêm luật mới. Tệp gốc `flags_01..04.csv` và `t3_flag_counts.csv` giữ đầy đủ mẫu số theo sequence/rule.

Precision riêng size_drift hiện1/1; đề nghị Rework track3/10–19 theo LBL, chưa có quyết định cả nhóm và7cờ còn chờ. QC6 tiếp tục chua_kiem/Hold. T1 đã được Hải ghi nhận; team/thresholds đạt. Các kết quả chạy trước được tái sử dụng, chưa được coi là hoàn tất xác nhận T3 hoặc đủ điều kiện khóa/holdout. Báo cáo cá nhân và Exit ticket được giữ nguyên.
