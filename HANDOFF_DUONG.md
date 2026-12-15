# Prompt bàn giao cho Agent của Dương · NHOM47 Day 27

> **Trạng thái 15/12/2026:** CVAT 2.85.0 đã nâng với backup/restore-test, check_setup đạt; Dương đã duyệt/applied ngưỡng tại bc9bb04. **Seq01 đã nạp tại task 114/job 103**, kiểm metadata và 200 cuboid qua DB chỉ đọc đạt; T1 còn chờ quan sát thật. [Biên nhận hiện tại](ket-qua/status_20261215.md); [checklist/lệnh hiện tại](ket-qua/manual_checklist.md). Nội dung bên dưới giữ như snapshot lịch sử; các câu chưa nâng/chưa duyệt mô tả phiên trước.

Dán phần dưới cho agent chạy trong repo `PHai237/K5-L2-DAY27-NHOM47-FusionAudit`:

---

Bạn tiếp quản toàn bộ phần kỹ thuật được phép của Lab Day 27 cho NHOM47 trên repo hiện tại. Hãy trực tiếp làm việc cho cả bốn vai Hải–Script, Dương–Guideline, Hạ–QC, Hùng–Audit/Điều phối trên một máy; không yêu cầu ba thành viên khác chạy Agent, không chỉ lập kế hoạch hoặc đưa hướng dẫn. Coach đã cho phép AI trên mã nguồn và số liệu. Đây là hỗ trợ của agent, không phải bằng chứng từng thành viên đã trực tiếp thực hiện.

Đầu tiên kiểm tra Git và cập nhật `origin/main` an toàn; giữ WIP và commit của người khác, không force push. Đọc README, RULES, RUBRIC, CHECKPOINTS, SUBMISSION, toàn bộ tài liệu Day27; sau đó đọc TEAM, PHAN-CONG, SETUP và `ket-qua/coordination.md`, `task_status.csv`, `submission_inventory.csv`, `guideline.md`, `qc_protocol.md`, `manual_checklist.md`, cùng các kết quả hiện có. Các tài liệu setup/T1 cũ là snapshot; ưu tiên chỉ đạo mới và trạng thái hiện tại, không lấy file nháp làm bằng chứng đã hoàn tất.

Đã có số đo thật practice01–04: 41 track/808 bản ghi, 240 camera×frame, proposal threshold riêng, QC6 12 dòng chua_kiem/Hold và PDF 5 slide nháp. Tái sử dụng, không chạy lại vô ích. `thresholds_proposed.yaml` chưa được nhóm duyệt; `thresholds.yaml` vẫn là mẫu, audit chưa có dòng ảnh, T1 chưa có quan sát thật, T3 chưa chạy, chưa có lock/holdout. CVAT trên máy Hải lần cuối báo2.83.0, dưới yêu cầu ≥2.84.0; hãy kiểm trạng thái máy bạn bằng thao tác chỉ đọc, không suy máy bạn giống máy Hải.

Dataset, venv và ZIP không nằm trên Git. Nếu máy thiếu dữ liệu, tìm đúng gói practice do coach phát ở vị trí được người dùng cung cấp, kiểm cấu trúc và tính toàn vẹn trước; không tải nguồn khác hoặc tìm bản sạch. Bốn ZIP đã chuẩn bị trên máy Hải tại `C:\My Future\d27-cvat\seq01.zip` tới `seq04.zip`; các đường dẫn này không tự có trên máy Dương. Hash/cấu trúc nằm trong `ket-qua/cvat_packages.csv`. Chỉ tái tạo ZIP thiếu bằng script gốc từ practice thật, ghi ra ngoài repo.

Tiếp tục tối đa các công việc độc lập được phép: rà số liệu/đề xuất, hỗ trợ guideline và QC, quản lý audit/budget, báo cáo/slide, kiểm hồ sơ. Nếu T1/T2 còn chặn thì làm phần độc lập khác, không giả checkpoint đã qua. Sau khi có quan sát T1 thật và nhóm xác nhận ngưỡng, kiểm gate rồi mới chạy fusion checks T3, tổng hợp cờ; chỉ điền checked/correct, precision, root cause và quyết định theo bằng chứng thật. Tập hợp mọi thao tác người cần làm thành một checklist ngắn.

Ràng buộc bắt buộc: không nâng cấp, thay đổi hoặc restart CVAT/Docker/WSL; không động Day26/Build Phase. Không sửa logic gốc/test để ép pass. Không đưa ảnh dữ liệu vào AI. Không bịa quan sát, audit, tác giả, chữ ký hoặc việc thành viên đã làm; không trả lời câu đánh giá cá nhân thay thành viên. Không tự ghi task/nhãn CVAT khi chưa có quyền rõ ràng. Không đọc/giải nén/chạy holdout trước khi T1–T3 và lock hợp lệ, có quyền coach; không tự tạo tag lock-d27. Lần push bàn giao này đã được Hải cho phép riêng; các lần commit/push/tag tiếp theo cần quyền trong phiên của bạn, không coi bàn giao là quyền công bố không giới hạn.

Cuối phiên báo ngắn: đã trực tiếp làm gì theo bốn vai, file thay đổi, kết quả kiểm thật, gate đang dừng, việc người cần xác nhận và lệnh tiếp theo. Luôn phân biệt đề xuất/nháp, số liệu đo được và phần con người xác nhận. Không tuyên bố hoàn tất lab chỉ vì checker hoặc Git đã đạt.

---

Commit đồng bộ trước bàn giao đã được giữ trong lịch sử: `36d5550` của Dương. Phân vai/bí danh đã được đối chiếu lại theo chỉ đạo rõ ràng của Hải trong hội thoại: P1 Hải/script, P2 Dương/guideline, P3 Hạ/QC, P4 Hùng/audit và điều phối. Các câu trả lời cá nhân của commit Dương được giữ nguyên; chỉ cập nhật metadata vai.
