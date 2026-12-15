# Setup NHOM47 · VinUni AI20K K5 Level 2

> **Trạng thái 15/12/2026:** CVAT 2.85.0 đã nâng với backup/restore-test, check_setup đạt; Dương đã duyệt/applied ngưỡng tại bc9bb04. **Seq01 đã nạp tại task 114/job 103**, kiểm metadata và 200 cuboid qua DB chỉ đọc đạt; T1 còn chờ quan sát thật. [Biên nhận hiện tại](ket-qua/status_20261215.md); [checklist/lệnh hiện tại](ket-qua/manual_checklist.md). Nội dung bên dưới giữ như snapshot lịch sử; các câu chưa nâng/chưa duyệt mô tả phiên trước.

Ngày kiểm: 14/12/2026 (GMT+7). Đây là hồ sơ chuẩn bị, chưa phải bài kiểm định hoàn tất.

**Cập nhật mới nhất:** Codex đã được người dùng giao kỹ thuật tập trung cả bốn vai; có proposal ngưỡng riêng, QC6 chờ kiểm, bốn ZIP và 5 slide nháp. Không áp dụng proposal hoặc thay đổi CVAT. [coordination.md](ket-qua/coordination.md), [manual_checklist.md](ket-qua/manual_checklist.md) và inventory là trạng thái hiện tại; các ghi chú setup ban đầu bên dưới giữ để truy vết.

Phần setup dưới đây ghi lại trạng thái ban đầu. Sau phiên tiếp tục ngày 14/12/2026: người dùng đã xác nhận coach cho phép AI trên mã/số liệu; đã tạo ZIP seq01 ngoài repo và 4 bảng sức khỏe practice. T1 vẫn chưa hoàn tất quan sát CVAT. Trạng thái, số liệu và lệnh tiếp theo: [ket-qua/t1_status.md](ket-qua/t1_status.md). Các ghi chú “chưa chạy health” hoặc “chưa xác nhận AI” bên dưới thuộc snapshot setup ban đầu.

## Tài liệu đã đọc và phạm vi

Đã đọc README, RULES, CHECKPOINTS, SUBMISSION, RUBRIC, TEAM; toàn bộ `ngay-27/`; `docs/lab-day27.html`, `docs/lab/timer-lab-27.html`, `docs/images/cvat/NGUON-ANH.md`; các template trong `templates/` và `report/team/`. Đã đối chiếu các lệnh với `check_setup.py`, `labkit/__main__.py` và CLI script gốc. Tài liệu gốc giữ nguyên.

Chuẩn bị theo nhánh A vì Level 2 và yêu cầu giữ logic gốc. Nhóm chốt nhánh tại T1. Không sửa `scripts/`, `labkit/`, `tests/`, `check_setup.py` hoặc `requirements.txt`.

Thông tin 4 người tái sử dụng từ `../K5-L2-DAY26-NHOM47-Sequence-Tracking-ID/TEAM.md`; không lấy email từ suy đoán. Phân công xem [TEAM.md](TEAM.md). Tạo 4 mẫu báo cáo riêng, phiếu nháp cá nhân trong `local/`, khung slide và các mẫu kỹ thuật; chưa điền kết quả.

## Kết quả kiểm setup

| Mục | Bằng chứng trong phiên setup |
| --- | --- |
| Git ban đầu | Nhánh `main`, worktree sạch; HEAD `dea0e81`; chưa có tag local |
| Origin | `https://github.com/PHai237/K5-L2-DAY27-NHOM47-FusionAudit.git` |
| Upstream | `https://github.com/VinUni-AI20k/K5-L23-Day27-Fusion-Audit-Student.git` |
| GitHub | API đọc trả về `private=false`, `fork=true`, parent đúng repo Student, default branch `main`; danh sách collaborators chỉ có `PHai237`, chưa thấy 3 tài khoản còn lại; chưa kiểm pending invitations/LMS |
| Python | `.venv/Scripts/python.exe`: Python 3.14.7; pip 26.2.1 |
| Thư viện | NumPy 2.5.5, PyYAML 6.0.4, cvat-sdk 2.85.0 đã có sẵn; không cài lại |
| Phụ thuộc | `python -m pip check`: `No broken requirements found.` |
| Check cơ bản | `python check_setup.py`: exit 0, `Sẵn sàng`; chỉ chứng minh CLI script chạy được |
| Check dữ liệu | Sau khi nhận thông tin mới từ người dùng, `python check_setup.py --data data`: exit 0; kiểm cấu trúc riêng đạt cả 4 sequence |
| Check có dữ liệu/CVAT | Kiểm lại `python check_setup.py --data data --cvat-url http://localhost:8080`: exit 1 vì server CVAT 2.83.0 < 2.84.0. Trước khi container sẵn sàng từng gặp connection refused/502; API đã phản hồi ở lần kiểm cuối |
| Dataset | Đã thấy `day27_practice.zip` và `day27_holdout_seq05.zip` trong `C:/Users/Admin/Downloads`. Chỉ giải nén practice vào `data/`; holdout giữ nguyên tại Downloads |
| CVAT | API xác nhận 2.83.0; Docker chỉ đọc cho thấy `cvat/server:v2.83.0`, `cvat/ui:v2.83.0`, Traefik v3.6 đang chạy, cổng 127.0.0.1:8080. Không khởi động, nâng cấp hoặc đổi CVAT/Docker/WSL |
| `.gitignore` | Đã có data/local/gold, ảnh/PCD/BIN/ZIP và ngoại lệ CSV kết quả; bổ sung `.env`, `.env.*`, `coach/`, `answer_key*`, Python cache |

`data/` hiện chứa đúng sequence 01–04 từ ZIP practice. Đã kiểm CRC ZIP, không có đường dẫn `coach/`, không có sequence 05, và đối chiếu SHA-256 của đủ 332 tệp giải nén với từng entry trong ZIP: khớp. Cả 4 sequence đều có 20 frame nhãn, 20 PCD, 20 JPG cho mỗi cam01/cam03/cam05, đủ 3 JSON bắt buộc và calibration theo 20 frame. Chỉ kiểm cấu trúc/độ toàn vẹn; chưa đo sức khỏe track hoặc kết luận lỗi.

| Gói trong Downloads | Dung lượng (byte) | SHA-256 |
| --- | ---: | --- |
| `day27_practice.zip` | 12347178 | `e9658dbe3b1be48026c7af204320ba160a3138e49269f185fd0f313a2ee53c99` |
| `day27_holdout_seq05.zip` | 3101394 | `21804093beea0e147c4a07a706ca7f20bae288dd4d7fa575ed76de1833c0792d` |

Holdout chỉ được đọc như dãy byte để tính hash, chưa liệt kê entry, mở nội dung, giải nén hoặc chạy. Biên nhận kỹ thuật riêng tại `local/dataset_archive_check.json` và `local/dataset_structure_check.json`, bị Git bỏ qua. Chưa chạy health, bộ luật hoặc mở ảnh. Không truy cập/sửa dữ liệu Build Phase. Không lấy dữ liệu sạch từ nguồn khác, không tạo số liệu, không sửa nhãn.

Kiểm xác thực khác:

- `git diff --check`: đạt; quy tắc ignore cho data/local/venv/.env/coach/cache đã kiểm.
- `python -m labkit --checkpoint team`: exit 1 vì quan sát T1 còn placeholder, đúng với việc nhóm chưa quan sát.
- `python -m labkit --checkpoint thresholds`: exit 1 vì T1, thiếu 4 bảng health và 6 lý do ngưỡng. Chưa chạy các bước này trong phạm vi setup.
- `python tests/test_labkit.py` trên worktree đã cá nhân hóa TEAM: thất bại ở dòng 82. Test gốc đọc trực tiếp TEAM ở gốc rồi thay chuỗi tên mẫu `Nguyen Van An`; TEAM thật không còn chuỗi này nên phép thay tạo ca lỗi không xảy ra. Không sửa test hoặc logic để che lỗi.
- Cùng test gốc trên bản HEAD `dea0e81` lấy bằng `git show` vào thư mục tạm độc lập: exit 0, `test_labkit: OK`. Đây là kiểm công cụ với fixture tạm của bộ test gốc, không phải số liệu hoặc kiểm định dataset lab.

## AI và phần nhóm tự thực hiện

[RULES.md](RULES.md) quy định: “AI chỉ dùng khi coach cho phép và chỉ trên số liệu/mã nguồn, không đưa ảnh vào. Ghi rõ cách nhóm kiểm lại gợi ý.” Chưa có bằng chứng coach cho phép trong phiên này; cần xác nhận trước khi dùng AI trong phần làm bài. Phiên setup đã dùng Codex theo yêu cầu người dùng để chuẩn bị tài liệu và kiểm tra kỹ thuật; không được coi đây là xác nhận coach đã cho phép.

Cách kiểm gợi ý setup: đối chiếu danh tính với TEAM Day 26; đối chiếu phân vai, tên tệp và thứ tự lệnh với tài liệu gốc/CLI; chạy checker gốc, pip check và kiểm Git ignore; đọc lại UTF-8. Nhóm cần tự kiểm lại trước khi dùng. Lý do ngưỡng từ dữ liệu, quan sát CVAT, checked/correct, quyết định QC và Exit ticket để người học tự hoàn thiện. Các lý do ngưỡng vẫn trống, không thêm lý do giả chỉ để qua checker.

## Lệnh PowerShell theo checkpoint

Chạy từng chặng từ gốc repo. Đây là sổ lệnh tham khảo, không phải script tự động chạy toàn bộ. Các khối CVAT, commit/tag/push và holdout bên dưới chưa được thực hiện và nằm ngoài quyền setup hiện tại. Chỉ chạy các khối đó khi người dùng cho phép tương ứng và đủ điều kiện của đề. Nếu một lệnh lỗi, dừng chặng để xử lý trước khi tiếp tục.

### Chuẩn bị môi trường (đã có venv và đủ thư viện)

```powershell
$PyD27 = (Resolve-Path .\.venv\Scripts\python.exe).Path
$env:PYTHONUTF8 = '1'
& $PyD27 --version
& $PyD27 -m pip check
& $PyD27 check_setup.py
git status --short
git remote -v
```

Nếu dựng lại môi trường trên máy khác, dùng `python -m venv .venv` rồi `.\.venv\Scripts\python.exe -m pip install -r requirements.txt`. Python yêu cầu ≥ 3.10. Không cần cài lại trên máy hiện tại.

### Nhận dữ liệu trước T1

Đã thực hiện bước này cho `C:/Users/Admin/Downloads/day27_practice.zip`, không chạy lại lên dữ liệu đã có. Coach phát `day27_practice.zip` chứa sequence 01–04. Trước khi giải nén, chỉ kiểm danh sách đường dẫn ZIP; nếu có thư mục `coach/`, dừng và báo coach, không mở nội dung. Không giải nén holdout ở bước này.

Sau khi người dùng xác định đúng gói, không có `coach/` và chỉ chứa dữ liệu thực hành, giải nén sao cho các sequence nằm trực tiếp dưới `data/` (không bị lồng thêm thư mục). Ví dụ lệnh với đường dẫn nhập đúng:

```powershell
$PracticeZipD27 = 'C:\Users\Admin\Downloads\day27_practice.zip'
Expand-Archive -LiteralPath $PracticeZipD27 -DestinationPath .\data
& $PyD27 check_setup.py --data data
```

Kiểm đủ 01–04, mỗi sequence có `labels.json`, `calib_log.json`, `detections_2d.json`, 20 `lidar/*.pcd`, 20 ảnh mỗi cam01/cam03/cam05. `check_setup.py` chưa kiểm hết số lượng ảnh/frame và có thể bỏ sót sequence thiếu; cần đối chiếu cấu trúc thực tế. Nếu gói chứa `coach/` ở bất kỳ cấp nào, dừng và báo coach.

### T1 · 0–15 phút · checkpoint team

Kiểm chỉ đọc:

```powershell
& $PyD27 check_setup.py --data data --cvat-url http://localhost:8080
```

Khối dưới tạo task/đẩy nhãn lên CVAT, **chưa được phép thực hiện trong phiên setup**. Khi được cho phép, mỗi người chạy trên máy được phân công; đổi `$SeqD27` thành 01/02/03/04 theo TEAM, không dùng 05. ZIP nằm ngoài repo.

```powershell
$SeqD27 = '01'
$CvatUserD27 = Read-Host 'Tai khoan CVAT local cua nguoi giu sequence'
& $PyD27 scripts/build_cvat_task.py --seq "data/sequence_$SeqD27" --out "../d27-cvat/seq$SeqD27.zip"
& $PyD27 scripts/push_cvat_labels.py create --seq "data/sequence_$SeqD27" --zip "../d27-cvat/seq$SeqD27.zip" --group NHOM47 --host http://localhost:8080 --user $CvatUserD27
```

Nhập mật khẩu khi script hỏi, không lưu vào repo. Task tương ứng `D27-NHOM47-seq01` … `seq04`. Mỗi sequence trên một máy CVAT, tài khoản riêng. Nếu phiên bản CVAT chưa đạt yêu cầu của đề, báo người dùng/coach; không tự chạy `upgrade_cvat.sh`.

Nhóm quan sát frame 0 của sequence 01: chọn xe đỗ/xe chạy, ghi track và nhân chứng bất đồng trong TEAM. Lượt khởi động này không tính quỹ theo sổ lệnh gốc; các lượt xác nhận cờ sau đó phải ghi nhật ký.

```powershell
& $PyD27 -m labkit --checkpoint team
```

### T2 · 15–40 phút · checkpoint thresholds

Chỉ chạy trên dữ liệu thực hành thật 01–04:

```powershell
foreach ($s in '01','02','03','04') {
    & $PyD27 -m labkit --health "sequence_$s"
    if ($LASTEXITCODE -ne 0) { throw "Health sequence_$s that bai" }
}
if (-not (Test-Path ket-qua/thresholds.yaml)) {
    Copy-Item templates/thresholds.yaml ket-qua/thresholds.yaml
}
```

Bản thresholds đã được chép khi setup; không chép đè sau khi đã điền. Nhóm đọc phân bố cả 4 bảng rồi tự điền `# lý do:` trên từng dòng, giữ `calib_deg: 0.5`. Chưa có số liệu thì chưa chốt ngưỡng.

```powershell
& $PyD27 -m labkit --checkpoint thresholds
```

### T3 · 40–80 phút · checkpoint flags

```powershell
foreach ($s in '01','02','03','04') {
    & $PyD27 scripts/fusion_checks_l2.py --seq "data/sequence_$s" --thresholds ket-qua/thresholds.yaml --out "ket-qua/flags_$s.csv"
    if ($LASTEXITCODE -ne 0) { throw "Flags sequence_$s that bai" }
}
```

`audit_log.csv` và `check_report.md` đã có template, không chép đè nhật ký. Xác nhận ≥ 3 cờ mỗi luật hoặc tất cả nếu ít hơn. P4 ghi nhật ký (reason/finding/track_id đầy đủ), P1 điền checked/correct từ quan sát thật. Tổng ≤ 30 lượt, ≤ 10/sequence, ≤ 3/track. So xe đỗ/xe chạy cùng camera/đoạn frame; precision ghi đúng/đã xem. Nhắc cả sequence không có cờ; ghi mọi thay đổi ngưỡng trước khi khóa.

```powershell
& $PyD27 -m labkit --checkpoint flags
git diff --check
git status --short
```

**Điểm dừng hiện tại:** không commit, tag hoặc push. Khi hoàn tất T1–T3, checkpoint đạt, người dùng duyệt và cho phép khóa/công bố thì mới chạy từng lệnh đề yêu cầu ở phút 80:

```powershell
git add TEAM.md ket-qua
git diff --cached --check
git diff --cached
git commit -m "khoa nguong day 27"
git tag lock-d27
git push origin HEAD
git push origin lock-d27
```

Kiểm staged diff trước commit để đảm bảo chỉ hồ sơ được phép, không dữ liệu/ảnh/mật khẩu. Nếu cần lưu thêm báo cáo hoặc tài liệu setup, chọn tệp cụ thể sau khi duyệt. Không chạy lại hoặc ghi đè tag.

### T4 · 80–95 phút · checkpoint holdout · CHƯA ĐƯỢC CHẠY

Điều kiện bắt buộc: có quyền người dùng; T1–T3 hoàn tất; ngưỡng và hồ sơ đã commit, tag `lock-d27` đã được push và coach chấp nhận/phát `day27_holdout_seq05.zip`. Không mở, phân tích hay chạy sequence 05 trước điều kiện đó. Ngưỡng tại working tree phải đúng bản đã khóa. Không dùng health hoặc tính năng mới để dò holdout.

Sau khi đủ điều kiện và giải nén đúng gói holdout do coach phát vào `data/`, chạy đúng **một lần**, không tự chạy lại khi lỗi:

```powershell
& $PyD27 scripts/fusion_checks_l2.py --seq data/sequence_05 --thresholds ket-qua/thresholds.yaml --out ket-qua/flags_holdout.csv
& $PyD27 -m labkit --checkpoint holdout
```

Không chỉnh ngưỡng sau khi xem kết quả. Nếu cần CVAT cho seq05, chỉ sau điều kiện trên và khi có quyền thay đổi CVAT mới đóng gói/tạo task tương tự T1; mở ảnh tính vào quỹ còn lại. Chưa tạo `flags_holdout.csv` trong setup.

### T5 · 95–135 phút · checkpoint submit

`qc6.csv` và `decision.md` đã được chép mẫu, không chép đè. Nhóm tự điền từng camera × sequence với bằng chứng số. Chưa kiểm thì `sync_signature=chua_kiem`, Hold và điều kiện rõ ràng; không tự điền số 0 cho đại lượng chưa đo. Mã gốc theo đề: LBL/MDL/SNS/PRC. Quyết định ở đơn vị nhỏ nhất đủ bằng chứng.

Hoàn thiện `report/team/group_report.md`, 4 báo cáo cá nhân và 3 câu Exit ticket từng người. Từ `ket-qua/present_outline.md`, làm 5 slide và xuất `ket-qua/present.pdf` chỉ bằng bảng/biểu đồ/sơ đồ. Sau khi đủ hồ sơ:

```powershell
& $PyD27 -m labkit --checkpoint submit
git diff --check
git status --short
```

Checker chỉ soát cấu trúc, không xác nhận nội dung QC. Commit/push bản cuối vẫn chờ người dùng duyệt và cho phép; không có lệnh công bố tự động trong setup.

### T6 · 135–180 phút

Trình bày 6 phút, chất vấn 3 phút, mỗi kết luận trỏ được tới dòng bằng chứng. Mở fork ở cửa sổ ẩn danh để kiểm public. Mỗi thành viên tự nộp URL fork bằng tài khoản LMS riêng. Chưa xác định ca học/mốc coach, nên chưa chốt deadline: theo SUBMISSION, ca sáng 23:59 cùng ngày; ca chiều/tối 11:59 hôm sau (GMT+7), trừ khi coach công bố khác.

## Còn thiếu

- CVAT local đã chạy nhưng cần phiên bản server đạt yêu cầu ≥2.84.0; việc nâng cấp nằm ngoài quyền phiên setup hiện tại.
- Email để thành viên tự bổ sung; 3 tài khoản `pvd2201`, `hanguyen1406`, `hung-1503` chưa xuất hiện trong danh sách collaborator hiện tại (chưa kiểm lời mời đang chờ).
- Xác nhận của coach về AI, chốt nhánh và quan sát T1 của nhóm.
- Toàn bộ số đo T2, lý do ngưỡng, xác nhận cờ T3, khóa phút 80 được cho phép, T4, QC/báo cáo/slide và nộp LMS.

Các placeholder và lỗi checkpoint do chưa làm bài được giữ đúng thực trạng. Không tạo số liệu để checker báo đạt.
