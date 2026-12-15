# Điều phối kỹ thuật tập trung · vai Hùng · Codex hỗ trợ

> **Trạng thái 15/12/2026:** CVAT 2.85.0 đã nâng với backup/restore-test, check_setup đạt; Dương đã duyệt/applied ngưỡng tại bc9bb04. **Seq01 đã nạp tại task 114/job 103**, kiểm metadata và 200 cuboid qua DB chỉ đọc đạt; T1 còn chờ quan sát thật. [Biên nhận hiện tại](status_20261215.md); [checklist/lệnh hiện tại](manual_checklist.md). Nội dung bên dưới giữ như snapshot lịch sử; các câu chưa nâng/chưa duyệt mô tả phiên trước.

Phân vai vẫn Hải/script, Dương/guideline, Hạ/QC, Hùng/nhật ký và điều phối. Theo yêu cầu người dùng ngày 14/12/2026, Codex thực hiện kỹ thuật độc lập cho cả bốn vai trên máy hiện tại. Không gán các đầu ra do Codex tạo thành đóng góp trực tiếp đã được thành viên xác nhận. Chưa có chữ ký hoặc xác nhận nội dung của Dương/Hạ/Hùng/Hải ngoài chỉ đạo của người dùng trong hội thoại.

## Đầu ra theo vai

| Vai | Codex đã hỗ trợ thực hiện | Chờ xác nhận thật |
| --- | --- | --- |
| Hải | Giữ nguyên health CSV, đối chiếu 41 track/808 bản ghi; đo số liệu chi tiết bằng hàm gốc; chuẩn bị đủ 4 ZIP và kiểm byte/sidecar; lệnh import; kiểm hồ sơ/Git | T1 quan sát và quyền import; không sửa logic/test |
| Dương | 9 đề xuất key có lý do số liệu, YAML đề xuất riêng, guideline tách calibration/sync/nhãn | Duyệt/sửa đề xuất rồi mới áp dụng; không coi default là ngưỡng đã khóa |
| Hạ | QC6 12 dòng chua_kiem/Hold, 8 mục evidence pending manual, matrix mã nguyên nhân và quyết định nhỏ nhất | Xác nhận cờ/ảnh và chốt QC; số confirmed/false để trống |
| Hùng | Task status, kiểm inventory, báo cáo nhóm, 5 slide nháp, checklist người, hoạt động kỹ thuật tách audit | Nhật ký ảnh thật, báo cáo/slide cuối, câu cá nhân và LMS từng người |

`technical_activity.csv` chỉ ghi thao tác kỹ thuật có thật của phiên, không dùng thay `audit_log.csv`. Audit ảnh hiện không có dòng ghi; chỉ có thể kết luận số **lượt được ghi** là 0, không khẳng định ngoài phiên chưa ai mở ảnh. Codex không mở ảnh hoặc tạo lượt quan sát. Chưa có timestamp học viên hoặc finding được bịa để giữ chỗ.

## Gate và hồ sơ

T1 còn thiếu quan sát; CVAT API lần kiểm trước phản hồi 2.83.0, cần ≥2.84.0 theo đề. Chỉ kiểm chỉ đọc, không thay/restart CVAT/Docker/WSL. T2 có số đo và proposal, chưa duyệt/áp dụng. T3 chưa chạy. T4 không được mở khi chưa lock hợp lệ; không đọc ZIP holdout. T5 chỉ chuẩn bị QC/Hold chờ kiểm. T6 chưa có trình bày/nộp.

`present_draft.pdf` là nháp 5 trang ghi rõ chưa kiểm chứng, không phải `present.pdf` nộp cuối. Báo cáo nhóm ghi số thật, phần chưa làm ghi pending. Bốn báo cáo cá nhân giữ nguyên câu trả lời trống; không tự điền đánh giá cá nhân.

Kiểm tồn tại/schema không chấm nội dung và không vượt gate. `submission_inventory.csv` thể hiện riêng tồn tại và hoàn tất. `commit_candidates.csv` là snapshot trước công bố, không phải biên nhận push hoặc bài nộp đã đạt.

Cập nhật bàn giao: Hải đã cho phép commit/push phần WIP để Dương tiếp tục. Đã đồng bộ commit `36d5550` của Dương trước khi bàn giao, giữ nguyên phần câu trả lời cá nhân; metadata vai được đối chiếu lại theo phân công Hải đã chỉ định. Quyền công bố lần này không cho phép tag lock-d27 hoặc mở holdout. Prompt agent Dương ở [HANDOFF_DUONG.md](../HANDOFF_DUONG.md). Thành công push chỉ được ghi nhận sau khi Git remote được kiểm SHA, không thay cho hoàn tất lab/LMS.

Checklist con người gộp tại [manual_checklist.md](manual_checklist.md). Những hướng dẫn cũ yêu cầu mỗi thành viên chạy Agent/máy riêng đã được thay bằng chỉ đạo kỹ thuật tập trung mới; không chia sẻ tài khoản hoặc giả quan sát.
