# Báo cáo nhóm · Day 27

Bản nháp kỹ thuật do Codex hỗ trợ theo chỉ đạo người dùng; chưa được các thành viên xác nhận nội dung, chưa phải bài kiểm định hoàn tất. Phần quan sát, QC và cá nhân không được tự điền thay nhóm.

## 1. Thông tin nhóm

- Tên nhóm: NHOM47 · VinUni AI20K K5 Level 2
- Repo: [PHai237/K5-L2-DAY27-NHOM47-FusionAudit](https://github.com/PHai237/K5-L2-DAY27-NHOM47-FusionAudit)
- Nhánh thực hiện: A (chuẩn bị; nhóm chốt tại T1)
- Danh sách thành viên, MSSV và phân công vai: xem [TEAM.md](../../TEAM.md)

## 2. Tóm tắt ngưỡng và kết quả kiểm định

Đã đối chiếu 41 track/808 bản ghi cuboid practice: seq01 10/200, seq02 10/200, seq03 10/200, seq04 11/208. Bốn health CSV gốc giữ nguyên; bảng chi tiết và phân bố nằm trong `ket-qua/t2_*.csv`. Có 41 dòng đo track và 240 dòng camera×frame trong `practice_*_evidence.csv`/`practice_camera_frame.csv`.

- Dương (P2) đã duyệt giữ nguyên đề xuất và áp dụng vào `ket-qua/thresholds.yaml` tại commit `bc9bb04`; xác nhận nằm trong `threshold_proposals.csv`. Chưa phải ngưỡng khóa; checkpoint thresholds còn chờ quan sát T1.
- Bảng đúng/sai bộ kiểm tra và tách calibration vs đồng bộ: xem `ket-qua/check_report.md`
- Audit hiện có 0 dòng lượt được ghi / quỹ 30; Codex không mở ảnh. Chưa xác nhận có thao tác ngoài phiên hay không. Mọi lượt xác nhận cờ thực tế phải được ghi sau, giới hạn 10/sequence và 3/track.

Số đo đáng kiểm: seq01/track3 max lệch dims so 3 frame đầu 25%; seq03/track2 yaw jump 180° tại frame6; seq03/track4 và /6 max step 84.458270/84.443851 m/s ở 11→12; seq04/track90 có 0 điểm hỗ trợ trong 8 frame4–11. Seq01/cam03 vượt 0.5° quy đổi residual ở 8–19; seq03/cam05 có gap proxy moving-static >6 px ở 0–9. Đây là dấu hiệu tự động, chưa phải lỗi confirmed hoặc góc xoay camera vật lý đã xác nhận.

## 3. Kết quả sequence kiểm tra (sequence 05)

Chưa đủ điều kiện khóa; chưa có tag `lock-d27`, chưa đọc/giải nén/chạy holdout trong phiên tiếp tục. Không có `flags_holdout.csv` hoặc kết quả để báo. Chỉ xử lý sau khi hồ sơ T1–T3 và lock hợp lệ được cho phép theo đề.

## 4. Quyết định bàn giao và điều kiện

Tổng hợp quyết định theo đơn vị nhỏ nhất (chi tiết trong `ket-qua/qc6.csv` và `ket-qua/decision.md`):

Đã chuẩn bị 12 dòng camera×sequence practice trong `ket-qua/qc6.csv`: tất cả `chua_kiem`, Hold chờ quan sát, số cờ đúng/sai và mã nguyên nhân để trống. Không diễn giải Hold này thành bằng chứng camera có lỗi. `qc_evidence_status.csv` có 8 mục numeric measured/manual pending; `decision.md` nêu điều kiện mở lại và chưa có quyết định bàn giao được nhóm xác nhận.

## 5. Tổng hợp đóng góp và phần nâng cao (nếu có)

- Chi tiết đóng góp cá nhân và Exit ticket nằm trong từng tệp `report/team/<MSSV>_<HoTen>.md`.
- Nếu có làm phần cộng điểm Xưởng tính năng CVAT: xem `ket-qua/cvat_features.md` và mã trong `ket-qua/tinh-nang/`.

Chưa làm phần cộng điểm; không có số trước/sau được xác nhận. Bốn báo cáo cá nhân vẫn là mẫu do từng thành viên tự hoàn thiện. Phân vai giữ nguyên; Codex hỗ trợ tập trung phần kỹ thuật của cả bốn vai trên một máy theo yêu cầu mới. Không gán việc Codex làm thành việc thành viên đã trực tiếp thực hiện.

Cập nhật 15/12/2026: Codex nâng CVAT lên 2.85.0 theo quyền người dùng sau backup/restore-test; check_setup đạt, fingerprint 14 bảng và số lượng nhãn cũ khớp. Chưa kiểm UI bằng mắt. Seq01 đã nạp task114/job103 và đối chiếu DB chỉ đọc đạt (10 track/200 cuboid); hiện vẫn dừng T1 vì cần quan sát thật; xem `ket-qua/status_20261215.md`. Đã chuẩn bị cả 4 ZIP practice tại `C:/My Future/d27-cvat/seq01..04.zip`; seq01 đã upload, seq02–04 chưa có bằng chứng upload trong phiên. Checklist thủ công gộp và lệnh tiếp theo: `ket-qua/manual_checklist.md`. Bản 5 slide `present_draft.pdf` là nháp, chưa thay `present.pdf` cuối.
