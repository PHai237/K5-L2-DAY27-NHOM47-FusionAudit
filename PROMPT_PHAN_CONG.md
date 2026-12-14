# Prompt phân công NHOM47 · Day 27

Lead: Phạm Văn Dương. Mỗi khối dưới đây là một tin nhắn dán nguyên cho một thành viên. Phân vai theo `TEAM.md`: P1 Hải (chạy lệnh), P2 Dương (guideline), P3 Hạ (QC), P4 Hùng (nhật ký + điều phối).

## Trạng thái chung lúc giao việc (14/12/2026)

- Máy Dương đã có dữ liệu practice 01–04 trong `data/` (hash khớp gói coach), 4 ZIP CVAT ở `../d27-cvat/`, `.venv` đủ phụ thuộc. `track_health_01..04.csv` chạy lại cho kết quả giống hệt bản đã commit.
- **Chặn chính:** CVAT trên máy Dương và máy Hải đều là 2.83.0; đề cần ≥2.84.0 để chiếu cuboid lên ảnh. Chưa tạo task CVAT, chưa có quan sát T1.
- Ngưỡng đang ở dạng đề xuất (`ket-qua/thresholds_proposed.yaml`), chưa ai duyệt. T3 chưa chạy. `audit_log.csv` chưa có dòng nào.
- `day27_holdout_seq05.zip` nằm trong Downloads máy Dương, **chưa mở**. Chỉ mở sau tag `lock-d27` và khi coach cho phép.
- Quy tắc chung: không đưa ảnh dữ liệu cho AI, không chụp màn hình CVAT vào repo, không ghi quan sát mình chưa tự nhìn, không trả lời phần cá nhân thay người khác.

---

## Prompt cho Phạm Hải · P1 Chạy lệnh

> Hải ơi, phần của bạn ở Day 27 lúc này:
>
> 1. **Kiểm CVAT máy bạn.** Mở `http://localhost:8080/api/server/about` và gửi lại số `version`. Nếu vẫn 2.83.0 thì đừng tự nâng cấp khi chưa hỏi coach (dễ ảnh hưởng Day26/Build Phase).
> 2. **Hỏi coach giúp nhóm:** "CVAT của nhóm là 2.83.0, đề cần ≥2.84.0. Nhóm được dùng 2.83.0, được cấp môi trường khác, hay được chạy `scripts/upgrade_cvat.sh`?" Gửi lại nguyên văn câu trả lời của coach.
> 3. **Khi CVAT dùng được:** tạo task seq01 trên máy bạn (ZIP `seq01.zip` bạn đã có ở `C:\My Future\d27-cvat\`):
>    `python scripts/push_cvat_labels.py create --seq data/sequence_01 --zip "C:\My Future\d27-cvat\seq01.zip" --group NHOM47 --host http://localhost:8080 --user <tai-khoan>`
>    Mật khẩu nhập khi script hỏi, không ghi vào tệp.
> 4. **T1 (bạn tự nhìn):** mở job `D27-NHOM47-seq01`, frame 0, xem cam01/cam03/cam05. Gửi lại 3 dòng: track ID một xe đỗ, track ID một xe chạy, và ba nhân chứng (điểm LiDAR, ảnh, cuboid) có đồng ý không, nếu không thì cái nào lệch. Lượt này không tính quỹ.
> 5. Đừng sửa `thresholds.yaml`, đừng chạy `fusion_checks_l2.py`, đừng tạo tag; agent bên Dương chạy sau khi ngưỡng được duyệt.
>
> Trả lời trong nhóm chat, ghi rõ cái nào bạn tự nhìn, cái nào là số từ script.

---

## Prompt cho Phạm Văn Dương · P2 Guideline (việc của chính lead)

> Việc của mình (Dương):
>
> 1. Đọc `ket-qua/thresholds_proposed.yaml` và `ket-qua/guideline.md`. Với từng key (6 key labkit bắt buộc có `# lý do:`, cộng `moving_speed_ms`: `calib_min_frames`, `moving_px`, `moving_speed_ms`, `size_cv`, `yaw_jump_deg`, `v_max_car_ms`, `no_support_frames`), chọn: **giữ** / **sửa thành X vì Y**.
> 2. Không đổi `calib_deg: 0.5`.
> 3. Ghi quyết định vào cột `member_confirmation` của `ket-qua/threshold_proposals.csv` (ví dụ `Duong duyet 14/12`), rồi báo agent để chép sang `ket-qua/thresholds.yaml` và chạy `--checkpoint thresholds`.
> 4. Giữ `day27_holdout_seq05.zip` nguyên trong Downloads.

---

## Prompt cho Nguyễn Nhật Hạ · P3 QC

> Hạ ơi, phần QC của bạn:
>
> 1. **Ngay bây giờ (không cần CVAT):** đọc `ket-qua/qc_evidence_status.csv` (8 nghi vấn E01–E08 có số đo) và `ket-qua/qc6.csv` (12 dòng đang `chua_kiem`/Hold). Góp ý: thứ tự ưu tiên xem E01–E08, và với mỗi nghi vấn thì mở camera/frame nào là đủ để kết luận. Gửi lại danh sách ưu tiên.
> 2. Đọc tóm tắt số đo calib vs đồng bộ: seq01/cam03 frame 8–19 xe đỗ ~19 px, xe chạy 19–22 px (lệch như nhau → nghi calibration, `SNS`); seq03/cam05 frame 0–9 xe đỗ 1,5–3,5 px, xe chạy 8,8–15,5 px (xe chạy lệch hơn → nghi đồng bộ, `SNS`/`PRC`). Đây là số đo, **chưa** phải kết luận. Bạn đồng ý dùng cách so này cho `check_report.md` không?
> 3. **Sau T3:** nhóm xem cờ trên CVAT; bạn chốt `qc6.csv` và `decision.md` theo đơn vị nhỏ nhất (camera từ frame F / một track / cả sequence). Mọi Hold/Rework cần `condition`. Chỉ đổi `chua_kiem` khi có người thật đã xem.
> 4. Tự điền báo cáo cá nhân `report/team/2A202603325_NguyenNhatHa.md` và 3 câu Exit ticket (không nhờ AI trả lời).

---

## Prompt cho Lê Trần Phi Hùng · P4 Nhật ký + Điều phối

> Hùng ơi, bạn giữ sổ audit duy nhất và giờ:
>
> 1. **Quỹ ảnh:** tối đa 30 lượt cả nhóm, 10 lượt/sequence, 3 lượt/track. Mỗi lượt mở ảnh (seq, frame, camera mới) = một dòng `ket-qua/audit_log.csv`: `seq,frame,track_id,cam,reviewer,reason,finding`, `reviewer` dùng bí danh P1–P4. Chỉ ghi khi người xem báo lại; không ghi trước.
> 2. **Mẫu tin nhắn để thành viên báo lượt xem:** `seq03 | frame 6 | track 2 | cam05 | P3 | lý do: yaw 180° frame 6 | thấy: ...`.
> 3. **Giờ:** phút 15 xong T1, phút 40 xong ngưỡng, phút 80 khóa (`--checkpoint flags` qua rồi mới tag `lock-d27`, tag do lead tạo khi nhóm đồng ý), phút 135 khóa bài.
> 4. **Slide:** dựa `ket-qua/present_outline.md`, làm `present.pdf` cuối 5 slide, mỗi kết luận một con số trỏ về tệp trong `ket-qua/`. Không dán ảnh dữ liệu hay ảnh CVAT. `present_draft.pdf` chỉ là nháp.
> 5. Tự điền báo cáo cá nhân `report/team/2A202603353_LeTranPhiHung.md` và 3 câu Exit ticket.

---

## Prompt cho agent (máy Dương) sau khi có xác nhận

> Tiếp tục Day 27 NHOM47 trên máy Dương. Đọc `PROMPT_PHAN_CONG.md`, `HANDOFF_DUONG.md`, `ket-qua/technical_activity.csv`. Dùng `.venv\Scripts\python.exe`, dữ liệu ở `data/`, ZIP ở `../d27-cvat/`.
> Đầu vào con người đã có: [dán: phiên bản CVAT/quyết định coach, quan sát T1 của Hải, duyệt ngưỡng của Dương, danh sách lượt xem].
> Việc: (1) nếu Dương đã duyệt, chép ngưỡng sang `ket-qua/thresholds.yaml`, chạy `labkit --checkpoint thresholds`; (2) khi T1 đã ghi và thresholds qua, chạy `fusion_checks_l2.py` cho 01–04 ra `ket-qua/flags_0N.csv` và đề xuất danh sách cờ cần xem trong quỹ 30/10/3; (3) khi có lượt xem thật, điền `checked/correct`, precision `đúng/đã xem` vào `check_report.md`; (4) chạy `--checkpoint flags`.
> Không mở `day27_holdout_seq05.zip`, không tạo tag, không commit/push, không ghi lên CVAT nếu chưa được cho phép trong phiên. Không đưa ảnh vào AI, không bịa quan sát.
