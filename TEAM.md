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
| 3 | Nguyễn Nhật Hạ | 2A202603325 | hgnguyen47347714@gmail.com | hanguyen1406 | P3 | Trưởng QC (`qc6.csv`, kiểm mỗi nhận định có số và bằng chứng) |
| 4 | Lê Trần Phi Hùng | 2A202603353 | | hung-1503 | P4 | Trưởng nhật ký kiêm Điều phối (`audit_log.csv`, quỹ 30 lượt, giữ giờ, 5 slide và báo cáo nhóm) |

Phần kỹ thuật được quản lý tập trung trên máy hiện tại. Bảng dưới phân công người phụ trách từng phần; kết quả kiểm và xác nhận được ghi riêng trong hồ sơ. Seq01 đã nạp tại task114/job103 và kiểm metadata/nhãn bằng DB chỉ đọc; Hải đã gửi ghi nhận T1 ở frame0 cho track1 và track7. Không chia sẻ tài khoản CVAT; Hùng vẫn giữ sổ audit duy nhất sau khi có quan sát thật.

| Sequence thực hành | Thành viên phụ trách theo phân công |
| --- | --- |
| sequence_01 | Phạm Hải (P1) |
| sequence_02 | Phạm Văn Dương (P2) |
| sequence_03 | Nguyễn Nhật Hạ (P3) |
| sequence_04 | Lê Trần Phi Hùng (P4) |

Mỗi người dùng CVAT local và tài khoản riêng. Holdout chưa phân máy, chưa được chạy.

## Ghi nhận T1 · Ba nhân chứng (frame 0, sequence 01)

Hải đã quan sát task114/job103, frame0 và gửi kết quả bằng chữ. Hai đối tượng được chọn theo nhóm tốc độ suy từ chuỗi nhãn; không tuyên bố đã quan sát chuyển động từ một ảnh tĩnh.

- Xe đỗ track: 1 — đại diện nhóm tốc độ thấp theo nhãn, trung vị khoảng0,580m/s; dùng làm proxy xe đỗ, chưa xác nhận đứng yên tuyệt đối bằng quan sát chuyển động.
- Xe chạy track: 7 — đại diện nhóm tốc độ cao theo nhãn, trung vị khoảng13,055m/s; dùng làm proxy xe chạy, không suy chuyển động chỉ từ frame0.
- Nhân chứng đang bất đồng (nếu có): Hải báo LiDAR/cuboid chưa khớp ở nóc/cạnh theo ghi nhận trước cho track1 và ở góc Top/Side cho track7. Hình chiếu track1: cam01 trùng, cam03 chưa rõ, cam05 trùng. Hình chiếu track7: cam01/cam03/cam05 đều trùng. Chưa đo độ vượt hoặc xác nhận nguyên nhân lỗi; không tự biến quan sát này thành cờ T3 đúng/sai.

Giữ nguyên “chưa rõ” ở track1/cam03. Phép chiếu metadata cho biết track1 ngoài FOV cam03; đây là số đo riêng, không thay nhận xét người xem. Không kết luận calibration/đồng bộ hoặc lỗi nhãn chỉ từ điểm vượt hộp. Lượt T1 frame0 được miễn quỹ theo đề, chưa thêm lượt tính quỹ hoặc checked/correct cho T3.

Nguồn: [ghi nhận bằng chữ](ket-qua/t1_observation.json), [diễn giải và lịch sử T1](ket-qua/t1_partial_observation.md). Báo cáo cá nhân/Exit ticket vẫn để từng thành viên hoàn thiện.

## Cá nhân

Mỗi thành viên tạo một báo cáo riêng trong `report/team/` theo dạng:

- [Phạm Hải](report/team/2A202604047_PhamHai.md)
- [Phạm Văn Dương](report/team/2A202603332_PhamVanDuong.md)
- [Nguyễn Nhật Hạ](report/team/2A202603325_NguyenNhatHa.md)
- [Lê Trần Phi Hùng](report/team/2A202603353_LeTranPhiHung.md)

Các tệp cá nhân hiện là mẫu, chưa có đóng góp hoặc câu trả lời Exit ticket được xác nhận.

## Kết quả hiện có

T3 đã commit/push và gắn tag `lock-d27` tại `e28db0c`. Trước khi mở ZIP, nhánh và tag remote được xác minh cùng trỏ đúng commit; SHA-256 ngưỡng khớp bản khóa. Script gốc đã chạy holdout đúng một lần: 20 frame, 10 track/200 bản ghi, xuất 3 cờ tự động; checkpoint holdout đạt. Chưa quan sát CVAT holdout, không xác nhận đúng/sai hoặc nguyên nhân từ riêng kết quả script.

Practice5đúng/3Hold,holdout3cờchưaCVAT;QC6=15Hold;PDF5slidecậpnhật. Bốn báocáocánhân/Exit ticket vẫnđểthànhviên tựhoànthiện.
