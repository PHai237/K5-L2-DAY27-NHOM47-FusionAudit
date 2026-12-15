# Kết quả holdout · NHOM47

T3 đã commit/push và gắn tag `lock-d27` tại `e28db0c`. Trước khi mở ZIP, nhánh và tag remote được xác minh cùng trỏ đúng commit; SHA-256 ngưỡng khớp bản khóa. Script gốc đã chạy holdout đúng một lần: 20 frame, 10 track/200 bản ghi, xuất 3 cờ tự động; checkpoint holdout đạt. Chưa quan sát CVAT holdout, không xác nhận đúng/sai hoặc nguyên nhân từ riêng kết quả script.

| Loại cờ holdout | Camera/track | Khoảng frame | Giá trị gốc | Xác nhận |
| --- | --- | --- | --- | --- |
| calib_step | cam01 | 12–19 | 0,75 độ quy đổi | Chưa kiểm CVAT |
| implied_speed | track3 | 14–15 | 95m/s | Chưa kiểm CVAT |
| implied_speed | track8 | 14–15 | 91m/s | Chưa kiểm CVAT |


Các giá trị từ flags_holdout.csv là đầu ra script gốc, chưa cóprecision/recall, gold hoặc sốđúng/sai holdout. checked/correct giữtrống. Không coi hai cờspeed này đúng chỉvì practice cócờ cùngloại đãxácnhận.

## Bảo toàn và thứ tự

- Tag/commit khóa:e28db0ca9398eb6e0cbeeb795a0b40eb23238a2b.
- ZIP nguồn được mở sau khi xác minh remote; SHA-256:21804093beea0e147c4a07a706ca7f20bae288dd4d7fa575ed76de1833c0792d.
- Ngưỡng SHA-256:ada78680cf2fd811286013995d2d5b8b1c1979c4884b88d3267f1eec6988e23a, giữnguyên saukhóa.
- Một lệnh scriptgốc được thựcthi lúc20:00:01–20:00:02 ngày15/12/2026 GMT+7; exit0. Xemholdout_run_receipt.json. Nhật kýlocal cóchốt chốngchạy lại.
- Không sửa code/test, nhãn hoặc dữliệupractice. Khôngđọcảnh hoặc mởCVAT đểtạoquan sát. Khôngthêm audit từcờ tựđộng; sổ giữ21/30lượt.

## QC hiện tại

QC6 có15dòng, thêm3camera seq05 ởchua_kiem/Hold vớiđiều kiệnkiểm rõ. Track-level flags khôngđược nhânthànhlỗi mọi camera. Không Release holdout hoặc gánSNS/LBL khi chưa cóbằngchứng xácnhận. Cóthể giữHold theoCHECKPOINTS nếuchưa kiểmxong.

Không chạy lại bộkiểmholdout, không tinhchỉnhngưỡng hoặc dời taglock. Nếu nhóm kiểmCVAT sauđó, chỉcậpnhậtghi nhận/checked/correct từquan sát thật vàgiữbiênnhận/hash đầu ragốc.
