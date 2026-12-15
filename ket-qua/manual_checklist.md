# Việc còn lại sau đối chiếu practice

Đã rà đủ practice 01–04 (41 track/808 bản ghi), ghi nguyên văn quan sát và giữ 21/30 lượt audit. Có 5 cờ được xác nhận: size_drift, size_plausible, no_support và 2 implied_speed; 3 cờ calibration/sync/yaw giữ Hold. Hai cờ vận tốc được xác nhận bằng đứt quãng tọa độ theo ID nhãn, không đổi nhận xét của Hải thành đã nhìn thấy đổi ID. Chưa khóa, tạo tag, commit, push hoặc chạy holdout.

1. Nhóm xét hồ sơ trước khóa: 3Hold (calibration,sync,yaw); đề nghị Rework nhãn track3/seq01,track5/seq04 vàbướcIDtrack4/6 seq03. Không cần trả lời lại bốn câu hỏi trước; không mở thêm ảnhseq03.
2. Chờ quyền tạo commit/push/tag lock-d27. Yêu cầu trước đây cấm thao tác này vẫn được giữ; chưa tạo tag hoặc thay đổi remote. Hồ sơ cụ thể ởprelock_review.md vàprelock_candidate_files.csv.
3. Sau khóa hợp lệ và được phép mới mở/chạyholdout một lần. Hiện chưa đọc/gỡnénsequence05. Không sửa ngưỡng sau khóa.
4. Bổ sung kết quảholdout thật vàoPDF/báo cáo. present.pdf hiện có5slide trạngthái với nội dung “chưacóholdout”; không phải xác nhậnT4/T6hoàn tất.
5. Mỗi người tự trảlời3câuExit ticket vàcácmục cá nhân; thamkhảo personal_evidence_pack.md. Mỗi người tựnộpLMS. Không thể điền thay hoặcchỉxóa placeholder để ép checkerpass.

Lệnh kiểm cấu trúc hiện tại:

```powershell
$PyD27 = (Resolve-Path .\.venv\Scripts\python.exe).Path
& $PyD27 -X utf8 -m labkit --checkpoint team
& $PyD27 -X utf8 -m labkit --checkpoint thresholds
& $PyD27 -X utf8 -m labkit --checkpoint flags
# Dừng trước commit/tag/push/holdout khi chưa được cho phép.
```
