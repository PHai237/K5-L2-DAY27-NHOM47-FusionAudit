# Bảng đúng/sai của bộ kiểm tra · Day27

Phụ trách: Hải/script, Dương/ngưỡng, Hạ/QC, Hùng/nhật ký. Quan sát trực tiếp hiện có do Hải (P1) cung cấp.

Đã tiếp nhận bổ sung của Hải cho các cảnh cũ: không thấy đảo hướng track2, không đổi chỗ track4/6, viền chiếu cam05 của track1/8 trùng, và box track5 seq04 quá dài. Audit giữ21/30 lượt (seq01=8,seq03=10,seq04=3), tối đa3/track. Cả8cờ đã xem mẫu;5 cờ đúng (size_drift, size_plausible, no_support và 2 implied_speed),3cờ còn bất đồng/chưa chốt. Chưa xác nhận cờ sai. Ngưỡng và dữ liệu giữ nguyên. T3 sau đó đã khóa/push e28db0c, holdout chạy một lần; xem mục cập nhật bên dưới.

| Loại cờ | Tổng | Đã xem mẫu | Đúng | Sai | Chưa chốt |
| --- | ---: | ---: | ---: | ---: | ---: |
| calib_step | 1 | 1 | 0 | 0 | 1 |
| moving_only | 1 | 1 | 0 | 0 | 1 |
| size_plausible | 1 | 1 | 1 | 0 | 0 |
| size_drift | 1 | 1 | 1 | 0 | 0 |
| yaw_flip | 1 | 1 | 0 | 0 | 1 |
| implied_speed | 2 | 2 | 2 | 0 | 0 |
| no_support | 1 | 1 | 1 | 0 | 0 |

Precision đúng/đã xem của riêng size_drift, size_plausible và no_support mỗi loại1/1. no_support chỉ xác nhận thiếu điểm, chưa xác nhận ghost. Toàn bộ có5cờ đúng/8cờ đã xem mẫu và3chưa chốt; implied_speed đúng/đã xem2/2 ở phạm vi đứt quãng tọa độ nhãn. Chưa công bố precision hoàn chỉnh hoặc coi3mục chưa chốt là sai. Không có gold để tính recall. Mỗi luật đã được xem tất cả cờ nếu ít hơn3.

## Cờ được xác nhận

- Seq01/track3: Hải thấy box quá dài từ frame10 soframe9; nhãn length4,351687→5,439609m (+25%), w/h không đổi. size_drift checked=yes/correct=yes; LBL theo rubric. Đề nghị Rework nhãn track3/10–19. Người xem chỉ kiểm9/10, khoảng10–19 từ metadata.
- Seq04/track5: Hải bổ sung “box quá dài thật, quá dài rồi” tại frame0. Nhãn length9,50m ở0–19. size_plausible checked=yes/correct=yes; LBL theo rubric. Đề nghị Rework nhãn track5/0–19; chưa coi cả20frame đều đã quan sát hoặc nhóm đã duyệt.
- Seq04/track90: Hải thấy hộp không có điểm mây ởframe4/11; số liệu0điểm sau lọc sàn tại8frame4–11. no_support checked=yes/correct=yes xác nhận thiếu hỗ trợ. Camera được báo thấybox; chưa xác nhận vật độc lập/FOV/che khuất/ghost hoặc LBL/MDL.

- implied_speed seq03/track4 và6: Hải trả lời không đổi chỗ/đổi cụm điểm ở11→12, giữ nguyên lời này. Đối chiếu chéo mới: cùng ID dịch8,44m/0,1s (84,458270/84,443851m/s), sang IDkia chỉ0,099048/0,061242m. Xác nhận2cờ đứt quãng quỹ đạo nhãn bằng số liệu, LBL theo rubric; IDswap là suy luận, không phải quan sát người xem. correct=yes, không sửa nhãn hoặc logic. Chi tiết practice_reconciliation.md.

## Ba cờ còn bất đồng/chưa chốt

- calib_step seq01/cam03: Hải báo track2/8 frame8 trùng; proxy15,787/18,302px tới detection2D mô phỏng. Đây không phải pixel đo bằng mắt. ZIP và metadata lưu khớp nguồn (sai khác0); chưa giải quyết bất đồng hình chiếu/proxy hoặc toàn đoạn8–19. Giữ Hold.
- moving_only seq03/cam05: Hải bổ sung viền chiếu track1/8 trùng ởframe0/10. Frame0 thuộc khoảng cờ0–9; frame10 là đối chứng ngoài khoảng. Mẫu trùng không chứng minh toàn đoạn sạch. Gap proxy >6px tại10frame0–9, max13,788112px chưa được quan sát xác nhận. Giữ Hold; không gán SNS/PRC hoặc correct=no cho cả đoạn.
- yaw_flip seq03/track2: Hải trả lời không thấy đảo đầu–đuôi ở5→6. Nhãn vẫn đo được bước180độ tại6; cuboid đối xứng có thể che thay đổi hướng. Ghi nguyên văn bằng chứng âm tính, chưa quy thành cờ sai chắc chắn hoặc lỗi LBL đã xác nhận. Giữ Hold.


Không yêu cầu người xem thay câu trả lời cho khớp script. Đã đủ trả lời bốn câu bổ sung; nếu không thể giải quyết bất đồng bằng mã/số liệu, lưu Hold và nêu khi nhóm/coach đối chiếu. Không tự gửi thông tin cho coach.

## Ngân sách và checkpoint

Audit21dòng gồm6LiDAR-only (cam trống),2camera-only và13cảLiDAR/camera. Có15lượt ảnh camera theo track-frame được báo xem;6lượt LiDAR-only tính bảo thủ vào quỹ. T1/frame0 miễn quỹ ghi riêng. Seq01=8/10,seq03=10/10,seq04=3/10; tối đa3/track. Bổ sung bằng chữ cho cảnh cũ không thêm dòng audit hoặc giả lượt xem mới.

team/thresholds/flags đạt cấu trúc; T3 đã khóa tại e28db0c, giữ3Hold có giới hạn. Ngưỡng Dương duyệt tại bc9bb04 giữ nguyên; seq02 không có cờ chưa chứng minh sạch. Đã có quyền khóa và xử lý holdout sau khi xác minh remote; không giả phê duyệtQC của từng thành viên. Holdout đã chạy một lần; submit còn4báo cáo cá nhân/Exit ticket. present.pdf có 5 slide trạng thái hiện tại, ghi rõ chưa có kết quả holdout hoặc cờ sai được xác nhận; nội dung cần cập nhật khi có bằng chứng mới.

Nguồn: audit_log.csv; t3_seq01_lidar_observations.json; t3_cam03_frame8_observation.json; t3_remaining_qc_observations.json (phiếu gốc); t3_qc_clarification.json (bổ sung nguyên văn); qc_evidence_status.csv.

## Đối chiếu bổ sung trước khóa

Đã rà đủ practice 01–04 (41 track/808 bản ghi), ghi nguyên văn quan sát và giữ 21/30 lượt audit. Có 5 cờ được xác nhận: size_drift, size_plausible, no_support và 2 implied_speed; 3 cờ calibration/sync/yaw giữ Hold. Hai cờ vận tốc được xác nhận bằng đứt quãng tọa độ theo ID nhãn, không đổi nhận xét của Hải thành đã nhìn thấy đổi ID. T3 đã khóa/push tại e28db0c; holdout đã chạy đúng một lần sau khi xác minh tag remote. Chi tiết ở holdout_summary.md.

Căn cứ mới: practice_reconciliation.md và practice_reconciliation.csv (30dòng). Các JSON phiếu/đối thoại ban đầu được giữ nguyên, không thêm lượt hoặc tạo quan sát mới. Hai cờimplied_speed chuyển sang xác nhận do phép đo liên tục ID bổ sung;3cờ còn Hold có giới hạn rõ ràng. Đã có quyền tạo lock theo lock_authorization.json; không giả xác nhậnQC của cả nhóm.

## Cập nhật T4 sau khóa

T3 đã commit/push và gắn tag `lock-d27` tại `e28db0c`. Trước khi mở ZIP, nhánh và tag remote được xác minh cùng trỏ đúng commit; SHA-256 ngưỡng khớp bản khóa. Script gốc đã chạy holdout đúng một lần: 20 frame, 10 track/200 bản ghi, xuất 3 cờ tự động; checkpoint holdout đạt. Chưa quan sát CVAT holdout, không xác nhận đúng/sai hoặc nguyên nhân từ riêng kết quả script.

| Loại cờ holdout | Camera/track | Khoảng frame | Giá trị gốc | Xác nhận |
| --- | --- | --- | --- | --- |
| calib_step | cam01 | 12–19 | 0,75 độ quy đổi | Chưa kiểm CVAT |
| implied_speed | track3 | 14–15 | 95m/s | Chưa kiểm CVAT |
| implied_speed | track8 | 14–15 | 91m/s | Chưa kiểm CVAT |

Không gộp3cờholdout chưaquan sát vào precisionpractice. Practice5đúng/3Hold vàaudit21giữnguyên; khôngsửa ngưỡng saukhóa.
