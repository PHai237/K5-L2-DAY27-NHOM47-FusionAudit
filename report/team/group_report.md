# Báo cáo nhóm · Day27 Fusion Audit

NHOM47 · VinUni AI20K K5 Level 2. Danh sách họ tên/MSSV trong TEAM.md.

## Phân công và nguồn xác nhận

| Thành viên | Phần phụ trách |
| --- | --- |
| Phạm Hải | Script, kiểm số liệu, Git và kết quả kỹ thuật |
| Phạm Văn Dương | Guideline, ngưỡng và căn cứ định lượng |
| Nguyễn Nhật Hạ | QC, phân loại nguyên nhân và điều kiện bàn giao |
| Lê Trần Phi Hùng | Nhật ký, điều phối, báo cáo và slide |

Đây là phân công trách nhiệm, không phải chữ ký xác nhận đã trực tiếp thực hiện mọi thao tác. Các quan sát hiện có do Hải/P1 cung cấp. Chưa có phê duyệt QC của cả nhóm hoặc câu trả lời Exit ticket của từng người để ghi thay.

## Practice và ngưỡng

Đã kiểm 41 track/808 bản ghi cuboid của sequence01–04, lần lượt 10/200,10/200,10/200,11/208. Bốn bảng track_health được giữ nguyên; bảng chi tiết có41dòng track và240dòng camera×frame. Dương đã duyệt thresholds.yaml tại bc9bb04; calib_deg=0,5 cố định theo đề.

T1 có ghi nhận của Hải cho track1/7 tại frame0: track1 cam01/05 trùng,cam03 chưa rõ; track7 cả3camera trùng,LiDAR lệch Top/Side. Chọn nhóm chậm/nhanh theo tốc độ nhãn, không tuyên bố đã nhìn thấy chuyển động từ ảnh tĩnh. Các lời gốc nằm trong t1_observation.json và cácJSONquan sát T3.

| Practice | Số cờ | Xác nhận hiện tại |
| --- | ---: | --- |
| 01 | 2 | size_drift track3 đúng; calib_step cam03 Hold |
| 02 | 0 | Không có cờ theo ngưỡng, chưa chứng minh sạch |
| 03 | 4 | Hai implied_speed đúng ở phạm vi quỹ đạo nhãn đứt quãng; moving_only/yaw_flip Hold |
| 04 | 2 | size_plausible track5 đúng; no_support track90 đúng ở phạm vi thiếu điểm |

Hải thấy boxtrack3 seq01 quá dài ởframe10 so9; nhãn length4,351687→5,439609m (+25%),w/h không đổi. Hải xác nhận track5 seq04 quá dài tại0; nhãn length9,50m ở0–19. Track90 ở4/11 có hộp nhưng không có điểm, phù hợp metadata0điểm sau lọc sàn ở8frame4–11; chưa đủ kết luận ghost/FOV/che khuất hoặc LBL/MDL.

Hải bổ sung không thấy đảo hướng track2,không đổi chỗ track4/6 và viền chiếu cam05 track1/8 trùng. Các lời này được giữ nguyên. Đối chiếu số liệu mới cho thấy cùngIDtrack4/6 dịch8,445827/8,444385m trong0,1s, ứng84,458270/84,443851m/s. Nối chéo sangIDkia ở12 chỉ0,099048/0,061242m: bằng chứng sai liên tục quỹ đạo nhãn, phù hợp giả thuyết IDswap. Hai cờspeed được xác nhận bằng số liệu; không ghi rằng Hải đã quan sát thấy đổi ID. Thí nghiệm cùngpose quayyaw180độ giữ nguyên tập8đỉnh (sai khác<1e-10m), nên đường bao không tự chứng minh hướng đầu–đuôi.

Tổng8cờ đã xem mẫu:5đúng,3Hold. Precision riêng implied_speed2/2; size_drift,size_plausible,no_support mỗi loại1/1 ở phạm vi đã nêu. Không có precision hoàn chỉnh toàn bộ hoặc gold để tính recall. Ba Hold giữ giới hạn trong check_report.md; không tạo cờ sai để đủ slide.

## Khóa T3 và chạy holdout

User đã cho phép commit/push/tag và xử lý holdout sau khi xác minh khóa remote. Commit e28db0ca9398eb6e0cbeeb795a0b40eb23238a2b chứa hồ sơ T1–T3,tag lock-d27 trỏ đúng commit. Nhánh và tag remote đã được kiểm khớp trước khi mở ZIP. Ngưỡng giữ SHA-256 ada78680cf2fd811286013995d2d5b8b1c1979c4884b88d3267f1eec6988e23a.

Script gốc chạy sequence05 đúng một lần sau khóa:20frame,10track/200bản ghi;3cờ tự động,exit0 và checkpoint holdout đạt. Biên nhận trong holdout_run_receipt.json; không chạy lại hoặc chỉnh ngưỡng sau khi xem kết quả.

| Cờ holdout | Camera/track | Khoảng frame | Giá trị gốc |
| --- | --- | --- | --- |
| calib_step | cam01 | 12–19 | 0,75 độ quy đổi |
| implied_speed | track3 | 14–15 | 95m/s |
| implied_speed | track8 | 14–15 | 91m/s |

Chưa quan sát CVAT holdout. checked/correct để trống, không xác nhận3cờ này đúng hoặc gán nguyên nhân từ riêng đầu ra script. Không gộp vào precisionpractice,không có recall/gold holdout. Không đọc hoặc đưa ảnh vào công cụ phân tích.

## QC, nhật ký và bàn giao

QC6 có15dòng camera×sequence, đềuHold với điều kiện mở lại, gồm3camera seq05 chưa được quan sát. Bằng chứng một track không được nhân thành lỗi cả3camera. Đề nghị Rework LBL đúngnhãn seq01/track3/10–19,seq04/track5/0–19 vàbước nối track4/6 seq03 tại11→12; khoảng từ metadata, không giả đã xem mọi frame. Chưa có phê duyệt nhóm hoặc sửa nhãn. Track90 và các cờ chưa rõ giữHold theo điều kiện trong decision.md.

Audit21lượt bảo thủ:6LiDAR-only cam trống,2camera-only và13cảhai. Có15lượt ảnh theo track-frame được báo xem;6LiDAR-only vẫn tính vào quỹ. T1/frame0 miễn quỹ ghi riêng. Seq01=8/10,seq03=10/10,seq04=3/10,tối đa3/track. Bổ sung bằng chữ và kết quả holdout không tạo lượt/quan sát mới. Quỹ còn9lượt nếu nhóm thực sự kiểm thêm.

## Hồ sơ và giới hạn còn lại

team/thresholds/flags/holdout đạt kiểm tra cấu trúc. present.pdf có5slide với kết quả thật, không ảnh dữ liệu; slide2 ghi rõ chưa có cờ sai chắc chắn. Theo yêu cầu hỗ trợ viết,4báo cáo cá nhân đã có bản nháp theo phân công, bằng chứng chung và3câu Exit ticket mỗi người. submit đạt cấu trúc. Các bản chưa được từng thành viên xác nhận; cần rà soát/chỉnh lại trước khi nộp, không coi ví dụ nhóm là trải nghiệm trực tiếp của người chưa quan sát. Phê duyệt QC,thuyết trình và từng người tự nộp URL fork trên LMS chưa được xác nhận.

CVAT2.85.0 có task114/job103 seq01,task115/job104 seq03,task116/job105 seq04 đã kiểm payload. Phiên khóa/T4 không thay đổi hoặc khởi động lại CVAT,Docker,WSL hay ảnh hưởng BuildPhase/Day26. Logic/test gốc không sửa. Test gốc còn giới hạn fixtureTEAM tên mẫu sau cá nhân hóa; không sửa test để ép pass. Tag lock-d27 giữ nguyên khi nhánh nhận commit kết quả sau T4.
