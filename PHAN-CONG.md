# Phân công NHOM47 · Day 27

| Bí danh | Thành viên | Phần phụ trách | Tệp chính |
| --- | --- | --- | --- |
| P1 | Phạm Hải | Script, dữ liệu, kết quả kỹ thuật và Git | track_health_01..04.csv, flags_01..04.csv, biên nhận import |
| P2 | Phạm Văn Dương | Guideline, lựa chọn ngưỡng và căn cứ định lượng | guideline.md, thresholds.yaml, threshold_proposals.csv |
| P3 | Nguyễn Nhật Hạ | Kiểm cờ, nguyên nhân gốc và quyết định QC | check_report.md, qc6.csv, decision.md, review_plan.csv |
| P4 | Lê Trần Phi Hùng | Nhật ký, ngân sách, điều phối, báo cáo và slide | audit_log.csv, group_report.md, present_draft.pdf |

Tên trong bảng là người phụ trách. Kết quả quan sát và xác nhận được ghi riêng; các mục chưa kiểm giữ trạng thái chờ.

Đã có41track/808bản ghi và8cờ practice (01=2,02=0,03=4,04=2). Dương đã duyệt ngưỡng. CVAT2.85.0; seq01 tại task114/job103 đã kiểm metadata/200cuboid khớp nguồn. Hải đã ghi nhận T1 cho track1/7, track1/cam03 còn chưa rõ; size_drift track3 đã checked=yes/correct=yes,7cờ còn chờ; audit8dòng:6LiDAR và2camera cam03/frame8; calib_step đã xem mẫu nhưng correct còn trống. QC6 gồm12dòng chua_kiem/Hold; có5slide nháp, chưa có PDF cuối.

Hùng giữ một sổ audit; quỹ30lượt toàn nhóm,10/sequence,3/track. Chỉ ghi lượt thực tế, không ghi kế hoạch xem thành lượt đã xem. Từng thành viên hoàn thiện báo cáo cá nhân/Exit ticket và tự nộp LMS.

Không thay CVAT/Docker/WSL, Day26 hoặc Build Phase; không sửa logic/test gốc. Holdout còn khóa, chưa có tag lock-d27. Chưa commit/push mới.

Đọc tiếp: [bàn giao Dương](HANDOFF_DUONG.md), [việc còn lại](PROMPT_PHAN_CONG.md), [checklist và lệnh](ket-qua/manual_checklist.md), [trạng thái](ket-qua/coordination.md).
