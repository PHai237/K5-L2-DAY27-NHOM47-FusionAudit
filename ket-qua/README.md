# Hồ sơ kỹ thuật NHOM47 · Day 27

Trạng thái hiện tại: T1 chưa hoàn tất quan sát CVAT. Đã kiểm kê practice và sinh 4 bảng sức khỏe bằng script gốc để chuẩn bị T2; chưa áp dụng ngưỡng hoặc chạy bộ luật xuất cờ. Audit vẫn chỉ có tiêu đề; QC6 đã chuẩn bị 12 dòng chua_kiem/Hold chờ kiểm, không có quan sát giả. Trạng thái cập nhật của cả bốn vai: [coordination.md](coordination.md). Các báo cáo T1 trước đây là snapshot lịch sử.

Phiên chuẩn bị tiếp theo đã đối chiếu đủ 41 track/808 bản ghi với nhãn nguồn và xuất bảng chi tiết, phân vị, số đếm theo giá trị tại [t2_preparation.md](t2_preparation.md). Quy trình nạp task/cuboid và đường dẫn ZIP có thật: [cvat_import_T1.md](cvat_import_T1.md).

| Tệp | Trạng thái / thời điểm hoàn thiện |
| --- | --- |
| `thresholds.yaml` | Chép nguyên mẫu; `calib_deg=0.5` giữ cố định; lý do còn trống, chờ phân bố 01–04 ở T2 |
| `audit_log.csv` | Chỉ header, chưa có lượt mở ảnh được ghi trong phiên setup |
| `check_report.md` | Mẫu trống; T3 tự điền đúng/đã xem, số px xe đỗ/xe chạy và ngưỡng đã đổi |
| `qc6.csv` | 12 dòng practice chua_kiem/Hold, confirmed/false trống, chưa hoàn tất T5 |
| `decision.md` | Hold chờ kiểm có điều kiện; chưa có phán quyết dữ liệu được nhóm xác nhận |
| `present_outline.md`, `present_draft.pdf` | 5 slide nháp chứa số thật/pending; chưa tạo `present.pdf` cuối |
| `cvat_features.md`, `tinh-nang/` | Khuôn phần cộng điểm, chưa triển khai |

`track_health_01..04.csv` đã do script gốc sinh từ practice thật: 10/10/10/11 track. `track_health_summary.csv` tổng hợp các bảng này; `t1_preflight.csv` là kiểm kê cấu trúc và tính toàn vẹn. `flags_01..04.csv` chưa được tạo, chờ nhóm hoàn tất T1 và chọn ngưỡng ở T2. Header cờ có sẵn trong `templates/flags.csv`.

`flags_holdout.csv` chỉ được sinh đúng một lần ở T4 sau khi đủ điều kiện trong [SETUP_DAY27.md](../SETUP_DAY27.md); chưa tạo tệp này. Chưa có tag `lock-d27`.

Nháp riêng nằm trong `local/` (bị Git bỏ qua), gồm 4 phiếu cá nhân tại `local/phieu-ca-nhan/`. Báo cáo nhóm và 4 báo cáo cá nhân nằm trong `report/team/`; còn placeholder để người làm tự điền.

Ngân sách: tối đa 30 lượt cả nhóm, 10 lượt/sequence, 3 lượt/track trong sequence. P4 là người duy nhất ghi nhật ký. Mỗi lượt mới phải có sequence, frame, track_id, camera, reviewer, reason, finding. Không điền precision khi chưa có mẫu đã xem. Khi đến hạn mà chưa kiểm xong, ghi `chua_kiem`, Hold và điều kiện kiểm thêm theo đề.

Không lưu ảnh dữ liệu, point cloud, zip task CVAT, mật khẩu hoặc đáp án coach trong hồ sơ công khai. Không đưa ảnh vào AI. Lệnh theo checkpoint và bằng chứng kiểm setup nằm trong [SETUP_DAY27.md](../SETUP_DAY27.md).

Phiên kỹ thuật tập trung đã thêm `practice_*` (41 track/240 camera-frame/12 camera-summary), `thresholds_proposed.yaml` và bảng đề xuất, guideline/QC protocol/evidence, inventory/checkpoint/activity và bốn ZIP chỉ nằm ngoài repo. Bản áp dụng thresholds giữ nguyên. Checklist thủ công duy nhất: [manual_checklist.md](manual_checklist.md). Danh sách tệp có thể xem xét commit như hồ sơ hoặc nháp: `commit_candidates.csv`; chưa có hành động Git công bố.
