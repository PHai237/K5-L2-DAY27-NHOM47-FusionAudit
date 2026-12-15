# Phản hồi phần giao Hải · phiên máy Hải

> **Trạng thái 15/12/2026:** CVAT 2.85.0 đã nâng với backup/restore-test, check_setup đạt; Dương đã duyệt/applied ngưỡng tại bc9bb04. **Seq01 đã nạp tại task 114/job 103**, kiểm metadata và 200 cuboid qua DB chỉ đọc đạt; T1 còn chờ quan sát thật. [Biên nhận hiện tại](status_20261215.md); [checklist/lệnh hiện tại](manual_checklist.md). Nội dung bên dưới giữ như snapshot lịch sử; các câu chưa nâng/chưa duyệt mô tả phiên trước.

Nguồn giao việc: `PROMPT_PHAN_CONG.md`, commit `cd83b96` của máy Dương. Đã cập nhật local `main` bằng fast-forward từ `658deba` tới `cd83b96`, giữ các thay đổi của Dương về lý do ngưỡng và nhật ký kỹ thuật.

## Đã thực hiện bằng script, không phải quan sát bằng mắt

- Kiểm lúc **14/12/2026 16:31:42 GMT+7**: `GET http://localhost:8080/api/server/about` trả **HTTP 200**, `version=2.83.0`.
- Bản này dưới yêu cầu **≥2.84.0** của đề. Không nâng cấp, thay cấu hình hoặc restart CVAT/Docker/WSL; không chạm Day26/Build Phase.
- Đây là kết quả Codex kiểm API trên máy Hải, không phải bằng chứng Hải đã mở job hoặc xác nhận hình chiếu. Biên nhận kỹ thuật: `local/hai_version_check.json`, không chứa mật khẩu.

## Tin nhắn Hải có thể gửi coach

> CVAT của nhóm NHOM47 hiện là 2.83.0, còn đề Day27 yêu cầu ≥2.84.0 để chiếu cuboid lên ảnh camera. Môi trường này đang dùng cho Day26/Build Phase nên nhóm chưa thay đổi. Coach cho nhóm dùng bản 2.83.0 theo cách nào, cấp môi trường khác, hay cho phép nâng cấp? Nhờ coach hướng dẫn rõ để nhóm tiếp tục T1 đúng quy định.

Chưa có câu trả lời coach được cung cấp trong phiên này. Không tự liên hệ coach hoặc gửi nhóm chat thay người dùng. Nếu coach cho dùng 2.83.0, cần ghi rõ cách đáp ứng phần chiếu/quan sát T1; chỉ lời cho phép dùng bản cũ chưa phải bằng chứng hình chiếu đã hoạt động. Bất kỳ nâng cấp nào vẫn cần người dùng cho phép riêng và bảo đảm không ảnh hưởng môi trường được bảo vệ.

## Ba dòng quan sát T1 còn chờ Hải tự nhìn

- Track ID xe đỗ: **chưa quan sát**.
- Track ID xe chạy: **chưa quan sát**.
- Ảnh, điểm LiDAR, cuboid đồng ý hay nguồn nào lệch: **chưa quan sát**.

Không dùng track phân nhóm từ script để điền ba dòng này. Chưa sửa mục T1 trong TEAM, chưa thêm audit ảnh, chưa tạo task seq01. Chưa sửa `thresholds.yaml`, chưa chạy T3/fusion checks, chưa tạo tag hoặc đọc holdout.

## Lệnh đã chuẩn bị để dùng khi đủ điều kiện

ZIP seq01 trên máy Hải: `C:\My Future\d27-cvat\seq01.zip`. Đường dẫn không tự tồn tại trên máy khác. Khi có hướng dẫn coach phù hợp và quyền nạp task, lệnh sau là thao tác tạo task/nạp cuboid, **chưa chạy**:

```powershell
$CvatUserD27 = Read-Host 'Tai khoan CVAT local'
.\.venv\Scripts\python.exe scripts/push_cvat_labels.py create --seq data/sequence_01 --zip 'C:\My Future\d27-cvat\seq01.zip' --group NHOM47 --host http://localhost:8080 --user $CvatUserD27
```

Sau khi task được tạo hợp lệ, Hải mở frame0 seq01, xem cam01/cam03/cam05 và tự gửi ba dòng quan sát. Agent máy Dương tiếp tục ngưỡng/checkpoint sau khi nhận đủ xác nhận; không tự suy rằng việc kiểm version đã hoàn tất T1.
