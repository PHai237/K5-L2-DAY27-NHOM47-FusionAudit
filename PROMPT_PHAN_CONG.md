# Việc còn lại theo phân công · NHOM47

> Cập nhật mới nhất 2026-12-15T17:44:50+07:00: Đã tiếp nhận bổ sung của Hải cho các cảnh cũ: không thấy đảo hướng track2, không đổi chỗ track4/6, viền chiếu cam05 của track1/8 trùng, và box track5 seq04 quá dài. Audit giữ21/30 lượt (seq01=8,seq03=10,seq04=3), tối đa3/track. Cả8cờ đã xem mẫu;3dấu hiệu đúng (size_drift, size_plausible, no_support),5cờ còn bất đồng/chưa chốt. Chưa xác nhận cờ sai. Ngưỡng và dữ liệu giữ nguyên; chưa lock, holdout, commit hoặc push.

Các số liệu2đúng/6chờ ở mốc trước đã được thay bằng3đúng/5chờ; bốn câu hỏi đã có trả lời. Chi tiết ở ket-qua/t3_qc_clarification.json và check_report.md.


> Trạng thái hiện tại 2026-12-15T17:29:12+07:00: Đã ghi đủ 13 mục QC Hải/P1 lưu lúc 17:25:28 ngày15/12/2026, nguyên văn trong t3_remaining_qc_observations.json. Audit hiện21lượt bảo thủ: seq01=8,seq03=10,seq04=3; tối đa3/track, không vượt quỹ30/10/3. Cả8cờ đã xem mẫu:2cờ đúng (size_drift và dấu hiệu no_support),6cờ chưa đủ kết luận; chưa xác nhận cờ sai. Không đồng nhất no_support với ghost. Không mở thêm ảnh seq03 vì đã10/10; xem lại đúng cảnh cũ được miễn lượt lặp. Chưa lock/holdout/commit/push.

Các đoạn bên dưới lưu các mốc chuẩn bị trước; số liệu hiện tại lấy từ check_report.md và validation_status.json.


> Trạng thái mới: seq03 đã nạp tại task115/job104 (10track/200cuboid); seq04 tại task116/job105 (11track/208cuboid hiển thị và1outside marker). Đã kiểm metadata và toàn bộ payload bằng API, không ghi nhận QC thay người xem. Phiếu kiểm6cờ còn lại: http://127.0.0.1:8278/ . Không cần nạp lại task hoặc nhập lại T1. Cam03/seq01 giữ Hold; metadata lưu trong task114 khớp nguồn, sai khác0.


## Hải · P1 · Script và Git

- Seq01 đã nạp task114/job103:20frame/60ảnh camera/10track/200cuboid; không tạo trùng task.
- T1 đã ghi nhận từ Hải: track1 cam01/05 trùng,cam03 chưa rõ; track7 cả3camera trùng,LiDAR lệch ở Top/Side. Phân nhóm đỗ/chạy dựa tốc độ nhãn và được ghi rõ nguồn.
- Checkpoint team/thresholds đã đạt. Tái sử dụng8cờ đã có để kiểm thực tế; không ghi đè bằng cách chạy lại fusion_checks.
- Sau xác nhận cờ, cập nhật checked/correct dựa trên audit thật và chạy checkpoint flags.

## Dương · P2 · Guideline và ngưỡng

- Ngưỡng đã được duyệt tại bc9bb04, có lý do và xác nhận trong threshold_proposals.csv; không cần duyệt lại hoặc chép lại.
- Đối chiếu trường hợp đúng/sai với guideline. Phân biệt residual quy đổi với góc calibration vật lý; tốc độ từ nhãn là proxy.
- Giữ calib_deg=0.5; chưa thay ngưỡng hoặc khóa khi chưa hoàn tất T1–T3.

## Hạ · P3 · QC

- Dùng review_plan.csv để chuẩn bị kiểm8cờ hiện có; đây là kế hoạch, chưa phải nhật ký quan sát.
- Với mỗi luật, kiểm≥3cờ hoặc tất cả nếu ít hơn. Ghi đúng/sai và căn cứ; chưa kết luận thì tiếp tục Hold.
- Chỉ xác nhận LBL/MDL/SNS/PRC khi có bằng chứng; không coi seq02 sạch vì0cờ, hoặc0điểm là bằng chứng chắc chắn box ma.
- Thu hẹp quyết định theo camera/track/đoạn nhỏ nhất có bằng chứng trong qc6.csv và decision.md.

## Hùng · P4 · Nhật ký và điều phối

- Giữ audit_log.csv duy nhất: quỹ30toàn nhóm,10/sequence,3/track; mỗi lượt có track_id,reason,finding,reviewer.
- Ghi kết quả thực tế được báo lại; không điền sẵn finding hoặc reviewer cho lượt chưa thực hiện.
- Hoàn thiện bảng precision đúng/đã xem sau QC. Chốt5slide cuối từ present_outline.md khi đủ bằng chứng, xuất present.pdf.
- Đối chiếu submission_inventory.csv; theo dõi báo cáo cá nhân/Exit ticket và việc tự nộp LMS của từng người.

## Thứ tự tiếp tục

T1 thật → checkpoint team → checkpoint thresholds → kiểm cờ/audit → checkpoint flags → xem xét điều kiện khóa → holdout một lần khi đủ quyền → QC/báo cáo/PDF cuối → checkpoint submit → nộp LMS.

Hiện dừng ở xác nhận cờ/audit T3; checker flags mới đạt cấu trúc. Không tạo tag, commit/push hoặc mở holdout trong phiên chuẩn bị này. Không thay hệ thống hay dữ liệu Day26/Build Phase. [Checklist và lệnh](ket-qua/manual_checklist.md).
