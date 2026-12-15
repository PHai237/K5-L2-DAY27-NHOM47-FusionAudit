# Bàn giao cho Dương · NHOM47 · 15/12/2026

> Cập nhật mới nhất 2026-12-15T17:44:50+07:00: Đã tiếp nhận bổ sung của Hải cho các cảnh cũ: không thấy đảo hướng track2, không đổi chỗ track4/6, viền chiếu cam05 của track1/8 trùng, và box track5 seq04 quá dài. Audit giữ21/30 lượt (seq01=8,seq03=10,seq04=3), tối đa3/track. Cả8cờ đã xem mẫu;3dấu hiệu đúng (size_drift, size_plausible, no_support),5cờ còn bất đồng/chưa chốt. Chưa xác nhận cờ sai. Ngưỡng và dữ liệu giữ nguyên; chưa lock, holdout, commit hoặc push.

Các số liệu2đúng/6chờ ở mốc trước đã được thay bằng3đúng/5chờ; bốn câu hỏi đã có trả lời. Chi tiết ở ket-qua/t3_qc_clarification.json và check_report.md.


> Trạng thái hiện tại 2026-12-15T17:29:12+07:00: Đã ghi đủ 13 mục QC Hải/P1 lưu lúc 17:25:28 ngày15/12/2026, nguyên văn trong t3_remaining_qc_observations.json. Audit hiện21lượt bảo thủ: seq01=8,seq03=10,seq04=3; tối đa3/track, không vượt quỹ30/10/3. Cả8cờ đã xem mẫu:2cờ đúng (size_drift và dấu hiệu no_support),6cờ chưa đủ kết luận; chưa xác nhận cờ sai. Không đồng nhất no_support với ghost. Không mở thêm ảnh seq03 vì đã10/10; xem lại đúng cảnh cũ được miễn lượt lặp. Chưa lock/holdout/commit/push.

Các đoạn bên dưới lưu các mốc chuẩn bị trước; số liệu hiện tại lấy từ check_report.md và validation_status.json.


> Trạng thái mới: seq03 đã nạp tại task115/job104 (10track/200cuboid); seq04 tại task116/job105 (11track/208cuboid hiển thị và1outside marker). Đã kiểm metadata và toàn bộ payload bằng API, không ghi nhận QC thay người xem. Phiếu kiểm6cờ còn lại: http://127.0.0.1:8278/ . Không cần nạp lại task hoặc nhập lại T1. Cam03/seq01 giữ Hold; metadata lưu trong task114 khớp nguồn, sai khác0.


Phân công: Hải/script và Git; Dương/guideline và ngưỡng; Hạ/QC; Hùng/nhật ký, báo cáo và slide. Bảng trách nhiệm ở [PHAN-CONG.md](PHAN-CONG.md).

## Kết quả bàn giao

- Practice01–04:41track/808bản ghi,4health CSV,41dòng track chi tiết,240dòng camera×frame.
- Ngưỡng đã được Dương duyệt và áp dụng tại bc9bb04; calib_deg=0.5, chưa khóa.
- Script gốc xuất8cờ:01=2,02=0,03=4,04=2. size_drift track3 đã checked=yes/correct=yes,precision riêng1/1;7cờ còn chờ.
- CVAT2.85.0; seq01 tại task114/job103 có20frame/10track/200cuboid khớp nguồn theo biên nhận. Hải đã ghi nhận T1 cho track1/7; track1/cam03 giữ chưa rõ.
- QC6:12dòng chua_kiem/Hold. Audit8lượt được ghi bảo thủ:6LiDAR cam trống và2ảnh cam03/frame8. Hải báo track2/8 trùng; calib_step đã xem mẫu nhưng chưa chốt đúng/sai vì khác proxy. Có báo cáo nhóm và5slide nháp; báo cáo cá nhân/Exit ticket còn chờ.

## Đầu vào và đường dẫn

Venv: .venv/Scripts/python.exe. Dữ liệu practice tại data/sequence_01 tới sequence_04. ZIP tại C:/My Future/d27-cvat/seq01.zip tới seq04.zip; hash trong ket-qua/cvat_packages.csv. Dữ liệu/venv/ZIP không đi cùng Git khi clone máy khác.

Không nạp lại seq01. Không chạy lại các phép đo hoặc fusion checks chỉ để tạo kết quả trùng. Dùng [review_plan.csv](ket-qua/review_plan.csv) khi đến bước kiểm cờ; ghi nhật ký thực tế riêng.

## Việc tiếp tục

T1 đã được ghi nhận, checkpoint team/thresholds đạt. Tiếp tục kiểm8cờ và audit; checker flags đạt cấu trúc chưa thay xác nhận đúng/sai. Hạ xác nhận đúng/sai và nguyên nhân; Hùng tổng hợp precision, QC và slide cuối. Chưa có tag lock-d27 hoặc kết quả holdout. Holdout chỉ sau đủ điều kiện khóa và quyền coach; không đọc trước.

Từng thành viên tự hoàn thiện báo cáo cá nhân và LMS. Chưa commit/push mới; giữ WIP của mọi người. Không thay CVAT/Docker/WSL, Day26/Build Phase hoặc logic/test gốc.

[Checklist/lệnh](ket-qua/manual_checklist.md) · [Trạng thái](ket-qua/status_20261215.md) · [Hồ sơ nộp](SUBMISSION.md)
