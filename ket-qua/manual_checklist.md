# Việc còn lại · NHOM47

> Cập nhật báo cáo cá nhân 2026-12-15T20:46:45+07:00: Bốn báo cáo cá nhân đã có bản nháp đủ nội dung và ba câu Exit ticket mỗi người theo yêu cầu hỗ trợ soạn của user. Tất cả checkpoint cấu trúc, gồm submit, hiện đạt. Các thành viên chưa xác nhận bản nháp; ví dụ nhóm không được ghi thành trải nghiệm cá nhân của người chưa quan sát. Cần đọc, chỉnh và xác nhận trước khi nộp. User đã chấp nhận bản hiện tại và cho phép commit/push; không giả chữ ký hoặc xác nhận nộp LMS của từng người. Xem individual_draft_status.json. Các ghi chú “cònmẫu/submitthiếu4báocáo” bên dưới là trạng thái trước khi soạn.


T3 đãkhóa/push e28db0c;T4 đãchạy mộtlần vàđạt. Khôngchạylại holdout hoặcđổi ngưỡng/dờitag. ĐãcóPDF5slide,báocáonhóm,15QC6Hold vàbiênnhận đầyđủ.

1. Hải,Dương,Hạ,Hùng tựhoànthiện báo cáo đúngMSSV và3câuExit ticket. Thamkhảo personal_evidence_pack.md;không gánquan sátHải cho người khác.
2. Nhóm xét3Holdpractice,3cờholdout chưaCVAT vàđềnghịReworkđúngtrack. Holdhợp lệ phải giữđiềukiện. Khôngtạo cờsai đểđủslide. Nếu xemCVATthêm, dùngđúngquỹ còn9lượt,khôngvượt3/track hoặc10/sequence.
3. Kiểm `submit`,ràbằngchứngvàthuyếttrình. Mỗi người tựnộplinkforklênLMS. Chưa cóbằngchứngđểghiđãnộp thay.

```powershell
$PyD27 = (Resolve-Path .\.venv\Scripts\python.exe).Path
& $PyD27 -X utf8 -m labkit --checkpoint submit
# Không chạy lại scripts/fusion_checks_l2.py chosequence05.
```
