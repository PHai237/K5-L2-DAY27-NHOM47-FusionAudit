# Báo cáo nhóm · Day27

> Đối chiếu trước khóa 2026-12-15T19:42:10+07:00: Đã rà đủ practice 01–04 (41 track/808 bản ghi), ghi nguyên văn quan sát và giữ 21/30 lượt audit. Có 5 cờ được xác nhận: size_drift, size_plausible, no_support và 2 implied_speed; 3 cờ calibration/sync/yaw giữ Hold. Hai cờ vận tốc được xác nhận bằng đứt quãng tọa độ theo ID nhãn, không đổi nhận xét của Hải thành đã nhìn thấy đổi ID. Chưa khóa, tạo tag, commit, push hoặc chạy holdout. Chi tiết: practice_reconciliation.md. Các số3đúng/5Hold ở mốc trước được thay bằng5đúng/3Hold sau phép đo bổ sung.


NHOM47 · VinUni AI20K K5 Level2. Họ tên/MSSV ở [TEAM.md](../../TEAM.md).

## Phân công và nguồn xác nhận

| Thành viên | Phụ trách |
| --- | --- |
| Phạm Hải | Script, kiểm số liệu và Git |
| Phạm Văn Dương | Guideline và ngưỡng |
| Nguyễn Nhật Hạ | QC và đề nghị bàn giao |
| Lê Trần Phi Hùng | Audit, điều phối, báo cáo và slide |

Tên trong bảng là trách nhiệm. Các quan sát trực tiếp hiện có do Hải/P1 cung cấp; chưa có xác nhận QC của Hạ/cả nhóm hoặc câu trả lời Exit ticket của từng người.

## Số liệu và ngưỡng

Practice01–04 có41track/808bản ghi cuboid: 10/200,10/200,10/200,11/208. Bốn health CSV giữ nguyên. Bảng số liệu chi tiết có41dòng track và240dòng camera×frame. Dương đã duyệt thresholds.yaml tại bc9bb04; calib_deg=0,5 cố định, chưa có khóa ngưỡng. Không thay ngưỡng sau quan sát.

## Kết quả kiểm và quan sát

Practice đã kiểm 41 track/808 bản ghi. Đã xem mẫu cả 8 cờ, xác nhận 5 cờ và giữ 3 cờ Hold (calibration, sync, yaw). Audit21/30 lượt, seq01=8/10, seq03=10/10, seq04=3/10, tối đa3/track. Hai implied_speed được xác nhận từ đứt quãng tọa độ nhãn và đối chiếu chéo, không ghi thành quan sát đổi ID của Hải. Ngưỡng gốc Dương duyệt giữ nguyên. Chưa có tag, commit, push mới hoặc truy cập holdout.

| Sequence | Cờ | Xác nhận hiện tại |
| --- | ---: | --- |
| 01 | 2 | size_drift đúng; calibration Hold |
| 02 | 0 | Không cócờ theo ngưỡng, chưa chứngminh sạch |
| 03 | 4 | 2implied_speed đúng ởphạmvi quỹđạo nhãn đứtquãng; sync/yaw Hold |
| 04 | 2 | size_plausible đúng; no_support đúng ởphạmvi thiếuđiểm, chưa ghost |

Hải xácnhận boxseq01/track3 quá dài từframe10 (+25%length từnhãn),seq04/track5 quá dài tại0 (length9,50m từnhãn),track90 khôngcóđiểm ở4/11 (metadata0điểm/8frame4–11). Bốn câu bổsung báo khôngthấy đảo hướng,không đổi chỗ,viềnchiếu trùng vàboxtrack5 quá dài; lời gốc giữ nguyên.

Đối chiếu mới xácnhận cùngIDtrack4/6 dịch8,445827/8,444385m trong0,1s, ứng84,458270/84,443851m/s. Nối chéo sangIDkia tại12 chỉ0,099048/0,061242m: bằngchứng sốliệu sai liên tụcID. Xácnhận2cờimplied_speed vàLBL theo rubric;IDswap là suy luận sốliệu,khôngphải lờiHải đãnhìn thấy. Thínghiệm cuboidquay180độ cùngpose giữ nguyên8đỉnh,sai khác<1e-10m;khôngthấy viềnđảo chưa bácbỏ bước yaw. Chưa cógold hoặc3cờsensor/yaw đượcchốt.

Precision riêng implied_speed2/2;size_drift,size_plausible,no_support mỗi loại1/1. Toàn bộ5đúng/8đãxemmẫu,3Hold;chưa côngbốprecision hoànchỉnh hoặc coiHold làsai. Không cógold đểtínhrecall. Các phépđo trongpractice_reconciliation.csv có30dòng;ngưỡng/đầu vào khôngđổi.

## QC và bàn giao

QC6 có12dòng camera×sequence, vẫn Hold với điều kiện riêng. Bằng chứng một track không được nhân thành lỗi3camera. Đề nghị Rework seq01/track3/10–19,seq04/track5/0–19 vàbướctrack4/6seq03 tại11→12, LBL; khoảng lấy từ metadata, người xem không tuyên bố đã kiểm mọi frame. Track90 giữ Hold nguyên nhân; chưa kết luận ghost hoặc LBL/MDL. Cam03/seq01 vàsync/yaw seq03 còn bấtđồng;2cờspeed xácnhận bằngsốliệu. Chi tiết ở decision.md vàqc_evidence_status.csv.

## Audit, checkpoint và hồ sơ còn thiếu

Audit có21dòng:6LiDAR-only cam trống,2camera-only và13cảhai. Có15lượt ảnh theo track-frame được báo xem;6LiDAR-only vẫn tính bảo thủ. T1/frame0 miễn quỹ ghi riêng. Bốn câu bổ sung không thêm lượt. Seq03 đủ10/10; tối đa3/track, toàn nhóm21/30.

team/thresholds/flags đạt cấu trúc; chưa có lock-d27. Holdout chưa đọc, giải nén hoặc chạy. Submit cònthiếu flags_holdout.csv và4báocáocánhân/Exit ticket. Cópresent.pdf5slide trạngthái,ghi rõ chưa cóholdout/cờsai xácnhận; từng thành viên phải tự nộp link fork trên LMS. Không có bằng chứng nộpLMS hoặc phê duyệt nhóm để ghi thay.

CVAT2.85.0: seq01 task114/job103, seq03 task115/job104, seq04 task116/job105 đã kiểm payload. Không sửa CVAT/Docker/WSL hoặc BuildPhase/Day26 trong phiênQC. Không sửa code/test gốc, tạo tag, commit hoặc push mới.
