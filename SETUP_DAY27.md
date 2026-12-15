# Setup Day27 · NHOM47 · 15/12/2026

> Trạngtháihiệntại sauT4: T3 đã commit/push và gắn tag `lock-d27` tại `e28db0c`. Trước khi mở ZIP, nhánh và tag remote được xác minh cùng trỏ đúng commit; SHA-256 ngưỡng khớp bản khóa. Script gốc đã chạy holdout đúng một lần: 20 frame, 10 track/200 bản ghi, xuất 3 cờ tự động; checkpoint holdout đạt. Chưa quan sát CVAT holdout, không xác nhận đúng/sai hoặc nguyên nhân từ riêng kết quả script. QC6có15Hold;chi tiếtmới ởholdout_summary.md vàpost_holdout_status.md. Những đoạnchuẩnbị/chưa-khóa bên dưới làlịch sử,mốcảnh/quan sátkhôngđổi.


VinUni AI20K K5 Level2 · repo PHai237/K5-L2-DAY27-NHOM47-FusionAudit.

Phụ trách: Hải/script, dữ liệu và Git; Dương/guideline/ngưỡng; Hạ/QC; Hùng/nhật ký, điều phối, báo cáo và slide. Họ tên/MSSV được đối chiếu với TEAM Day26; email còn để thành viên bổ sung.

## Trạng thái đã kiểm

| Hạng mục | Kết quả |
| --- | --- |
| Practice | 01–04:41track/808bản ghi; không dùng holdout |
| Python | .venv riêng; dùng requirements.txt, không đổi môi trường chung |
| CVAT | 2.85.0; biên nhận nâng cấp có backup/restore-test ở status_20261215.md |
| Seq01 | task114/job103,20frame/60ảnh camera/10track/200cuboid khớp nguồn |
| Ngưỡng | Dương đã duyệt tại bc9bb04; calib_deg=0.5, chưa khóa |
| Cờ | 8cờ:01=2,02=0,03=4,04=2; chưa xác nhận đúng/sai |
| QC và báo cáo | 12dòng chua_kiem/Hold, audit0dòng; báo cáo nhóm và5slide nháp |
| Điểm chặn | T1 đã ghi nhận, team/thresholds đạt; còn kiểm8cờ/audit T3 trước khóa |

## Dữ liệu và Git

Practice tại data/sequence_01 tới sequence_04. ZIP ngoài repo tại C:/My Future/d27-cvat/seq01.zip tới seq04.zip; hash/cấu trúc ở ket-qua/cvat_packages.csv. Seq01 đã nạp, không tạo trùng.

.gitignore loại data/,local/,.venv/,ảnh/PCD/ZIP,mật khẩu và đáp án coach; chỉ cho CSV/JSON kết quả cần thiết trong ket-qua/. Giữ nguyên hai ảnh minh họa README do đề cung cấp. Không thêm dataset/ảnh CVAT/secrets vào Git.

Remote origin: https://github.com/PHai237/K5-L2-DAY27-NHOM47-FusionAudit.git. Các sửa đổi hiện giữ local; chưa commit/push mới, chưa có tag lock-d27.

## Cách kiểm chứng

Coach đã cho phép hỗ trợ trên mã nguồn và số liệu. Đối chiếu số đếm với CSV/nhãn practice gốc; giữ nguyên logic kiểm định và ngưỡng đã duyệt. Các nhận định từ số đo là nghi vấn, cần kiểm thực tế trước khi ghi checked/correct, nguyên nhân hoặc quyết định cuối. Tuân thủ [RULES.md](RULES.md).

## Lệnh theo checkpoint

```powershell
$env:PYTHONUTF8 = '1'
$PyD27 = (Resolve-Path .\.venv\Scripts\python.exe).Path
& $PyD27 --version
& $PyD27 -m pip check
& $PyD27 check_setup.py --data data --cvat-url http://localhost:8080
if ($LASTEXITCODE -ne 0) { throw 'Dung: setup chua dat' }
# T1 da ghi nhan tu Hai; kiem lai cac gate khi can.
& $PyD27 -m labkit --checkpoint team
if ($LASTEXITCODE -ne 0) { throw 'Dung: T1 chua dat' }
& $PyD27 -m labkit --checkpoint thresholds
if ($LASTEXITCODE -ne 0) { throw 'Dung: T2 chua dat' }
# TAI SU DUNG flags_01..04.csv, khong ghi de ket qua hien co.
# DUNG: kiem co, audit va checked/correct bang quan sat thuc te.
& $PyD27 -m labkit --checkpoint flags
if ($LASTEXITCODE -ne 0) { throw 'Dung: T3 chua dat' }
```

Sau T3 còn điều kiện khóa/ngưỡng, holdout một lần, QC và hồ sơ cuối theo [CHECKPOINTS.md](CHECKPOINTS.md) và [SUBMISSION.md](SUBMISSION.md). Chưa thực hiện các bước đó trong phiên này. Không đổi CVAT/Docker/WSL hay ảnh hưởng Day26/Build Phase. Báo cáo cá nhân/Exit ticket do từng thành viên hoàn thiện.

[Checklist thủ công](ket-qua/manual_checklist.md) · [Hướng dẫn import](ket-qua/cvat_import_T1.md) · [Trạng thái](ket-qua/status_20261215.md)
