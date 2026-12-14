# Phân công NHOM47 · Day 27 · bàn giao kỹ thuật tập trung

Phân công hiện tại theo chỉ đạo của Hải trong hội thoại; thay cách phân vai/bí danh ở bản `36d5550`. Commit của Dương vẫn được giữ trong lịch sử. Không thay câu trả lời cá nhân, chỉ đồng bộ metadata vai.

| Bí danh | Thành viên | Vai học tập giữ nguyên | Agent hỗ trợ |
| --- | --- | --- | --- |
| P1 | Phạm Hải | Script Operator, kết quả kỹ thuật và Git | Agent của Dương tiếp quản kỹ thuật |
| P2 | Phạm Văn Dương | Guideline, đề xuất ngưỡng và lý do | Agent của Dương tiếp quản kỹ thuật |
| P3 | Nguyễn Nhật Hạ | QC Lead, QC6 và quyết định | Agent của Dương tiếp quản kỹ thuật |
| P4 | Lê Trần Phi Hùng | Nhật ký kiêm Điều phối | Agent của Dương tiếp quản kỹ thuật |

Agent thực hiện toàn bộ công việc kỹ thuật được phép của bốn vai trên một máy, không yêu cầu các thành viên khác chạy Agent. Dương là người nhận bàn giao kỹ thuật phiên tiếp theo; không coi việc agent làm là việc từng thành viên đã trực tiếp xác nhận.

Đã có 41 track/808 bản ghi, bảng phân bố và số đo chi tiết, proposal threshold riêng, QC6 chờ kiểm, báo cáo và 5 slide nháp. T1 còn thiếu quan sát; ngưỡng áp dụng chưa chốt; T3 chưa chạy; chưa lock/holdout. Bốn ZIP tồn tại trên máy Hải ngoài repo, không tự xuất hiện khi clone máy Dương.

Không nâng cấp/đổi/restart CVAT, Docker, WSL; không động Day26/Build Phase; không đưa ảnh vào AI; không giả quan sát/audit/kết quả/đóng góp. Không tự trả lời phần cá nhân hoặc mở holdout trước đủ gate. Việc chưa kiểm giữ `chua_kiem/Hold` và điều kiện rõ ràng. Hùng giữ danh nghĩa sổ audit duy nhất; agent chỉ ghi khi có quan sát thật được cung cấp hoặc thao tác hợp lệ có bằng chứng, không đếm log kỹ thuật thành lượt ảnh.

Hải đã cho phép push phần WIP lần bàn giao này. Quyền đó không bao gồm tag `lock-d27` hoặc quyền tự công bố mọi lần sau. Git đã push cũng không chứng minh lab hoặc LMS hoàn tất.

Đọc tiếp: [prompt cho agent Dương](HANDOFF_DUONG.md), [trạng thái điều phối](ket-qua/coordination.md), [checklist thủ công gộp](ket-qua/manual_checklist.md), [guideline đề xuất](ket-qua/guideline.md), [QC protocol](ket-qua/qc_protocol.md). Từng thành viên tự làm phần đánh giá cá nhân và tự nộp LMS khi hồ sơ đủ điều kiện.
