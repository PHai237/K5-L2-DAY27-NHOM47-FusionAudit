# Team · Day 27

## Thông tin nhóm

- Tên nhóm (mã nhóm): NHOM47
- Lớp / Level: VinUni AI20K · K5 · Level 2 (L2)
- Nhánh thực hiện: A (Cơ bản), chuẩn bị theo giới hạn chỉ chỉnh ngưỡng; nhóm chốt tại T1.
- Repo nhóm: [PHai237/K5-L2-DAY27-NHOM47-FusionAudit](https://github.com/PHai237/K5-L2-DAY27-NHOM47-FusionAudit)
- Trưởng nhóm: Phạm Hải (GitHub `PHai237`).

## Thành viên

Nhóm 4 người. Họ tên, MSSV, STT và GitHub lấy từ `TEAM.md` của repo Day 26 tại `../K5-L2-DAY26-NHOM47-Sequence-Tracking-ID/TEAM.md`. Email chưa được cung cấp, từng thành viên tự bổ sung. Phân công dưới đây dành cho Day 27, chưa phải xác nhận phần việc đã làm. Dùng bí danh khi ghi cột `reviewer` trong `ket-qua/audit_log.csv`.

| STT | Họ tên | MSSV | Email | GitHub | Bí danh | Vai trò |
| --: | ------ | ---- | ----- | ------ | ------- | ------- |
| 1 | Phạm Hải | 2A202604047 | | PHai237 | P1 | Người chạy lệnh (`labkit`, `fusion_checks_l2.py`, giữ tên tệp) |
| 2 | Phạm Văn Dương | 2A202603332 | | pvd2201 | P2 | Trưởng guideline (chốt `thresholds.yaml`, lý do từ phân bố cả 4 sequence) |
| 3 | Nguyễn Nhật Hạ | 2A202603325 | | hanguyen1406 | P3 | Trưởng QC (`qc6.csv`, kiểm mỗi nhận định có số và bằng chứng) |
| 4 | Lê Trần Phi Hùng | 2A202603353 | | hung-1503 | P4 | Trưởng nhật ký kiêm Điều phối (`audit_log.csv`, quỹ 30 lượt, giữ giờ, 5 slide và báo cáo nhóm) |

Theo yêu cầu cập nhật ngày 14/12/2026, Codex hỗ trợ tập trung phần kỹ thuật của cả bốn vai trên máy hiện tại; không yêu cầu Dương, Hạ, Hùng chạy Agent hoặc thao tác máy khác. Phân vai học tập vẫn giữ nguyên. Bảng dưới là trách nhiệm theo vai, không xác nhận từng người đã trực tiếp chạy hoặc quan sát. Seq01 đã nạp tại task114/job103 và kiểm metadata/nhãn bằng DB chỉ đọc; chưa có ghi nhận quan sát T1. Không chia sẻ tài khoản CVAT; Hùng vẫn giữ sổ audit duy nhất sau khi có quan sát thật.

| Sequence thực hành | Vai thành viên theo phân công, kỹ thuật Codex hỗ trợ tập trung |
| --- | --- |
| sequence_01 | Phạm Hải (P1) |
| sequence_02 | Phạm Văn Dương (P2) |
| sequence_03 | Nguyễn Nhật Hạ (P3) |
| sequence_04 | Lê Trần Phi Hùng (P4) |

Mỗi người dùng CVAT local và tài khoản riêng. Holdout chưa phân máy, chưa được chạy.

## Ghi nhận T1 · Ba nhân chứng (frame 0, sequence 01)

Chuẩn bị kỹ thuật đã xong: dữ liệu practice 01–04, CVAT2.85.0, task114/job103 với 20 frame/10 track/200 cuboid khớp nguồn. Mục quan sát thật bên dưới còn chờ người học, nên checkpoint `team` chưa hoàn tất. Mở [job103 tại frame0](http://localhost:8080/tasks/114/jobs/103?frame=0) và dùng [phiếu T1](ket-qua/t1_observation_form.html) để ghi nhận; không suy ra quan sát từ metadata hoặc số đo.

- Xe đỗ track: ...
- Xe chạy track: ...
- Nhân chứng đang bất đồng (nếu có): ...

## Cá nhân

Mỗi thành viên tạo một báo cáo riêng trong `report/team/` theo dạng:

- [Phạm Hải](report/team/2A202604047_PhamHai.md)
- [Phạm Văn Dương](report/team/2A202603332_PhamVanDuong.md)
- [Nguyễn Nhật Hạ](report/team/2A202603325_NguyenNhatHa.md)
- [Lê Trần Phi Hùng](report/team/2A202603353_LeTranPhiHung.md)

Các tệp cá nhân hiện là mẫu, chưa có đóng góp hoặc câu trả lời Exit ticket được xác nhận.

## Sử dụng AI

Đã dùng Codex để đọc hướng dẫn, chuẩn bị hồ sơ và kiểm tra kỹ thuật theo yêu cầu setup. Ngày 14/12/2026, người dùng xác nhận trong hội thoại: “Đã được coach cho phép” dùng AI trên mã nguồn và số liệu Day 27. Không đưa ảnh vào AI, không trả lời Exit ticket thay thành viên.

Phiên tiếp tục đã chạy script gốc sinh bảng sức khỏe practice 01–04 và tóm tắt số liệu để nhóm xem. Dương đã duyệt và áp dụng ngưỡng tại commit bc9bb04, chưa khóa hoặc xác nhận cờ. Cách kiểm gợi ý: đối chiếu CSV với script gốc, kiểm hash nguồn, kiểm ZIP đóng gói và đối chiếu hướng dẫn. Nhóm vẫn phải kiểm lại trên CVAT. Xem [trạng thái T1](ket-qua/t1_status.md) và [hồ sơ setup](SETUP_DAY27.md).

Phiên tập trung đã chuẩn bị thêm phép đo practice, ngưỡng được Dương duyệt, QC6 chờ kiểm và báo cáo nháp. Nguồn gốc công việc và trạng thái xác nhận xem [coordination.md](ket-qua/coordination.md). Quan sát CVAT và quyết định QC chưa có xác nhận; quyền AI là xác nhận của người dùng trong hội thoại, không phải chữ ký của thành viên.
