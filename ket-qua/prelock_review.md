# Hồ sơ để nhóm duyệt trước khóa T3

Practice đã kiểm 41 track/808 bản ghi. Đã xem mẫu cả 8 cờ, xác nhận 5 cờ và giữ 3 cờ Hold (calibration, sync, yaw). Audit21/30 lượt, seq01=8/10, seq03=10/10, seq04=3/10, tối đa3/track. Hai implied_speed được xác nhận từ đứt quãng tọa độ nhãn và đối chiếu chéo, không ghi thành quan sát đổi ID của Hải. Ngưỡng gốc Dương duyệt giữ nguyên. Chưa có tag, commit, push mới hoặc truy cập holdout.

## Nội dung cụ thể đã chuẩn bị

- TEAM và T1 từ ghi nhận thực tế của Hải; 4healthCSV và thresholds.yaml Dương đã duyệt; 8cờ với checked/correct; audit21; check_report có mẫu số, giới hạn và3Hold.
- Đối chiếu bổ sung có30dòng sốliệu vàSHA-256 đầu vào; không đọcảnh/PCD/ZIP/holdout,không sửa code/test/nhãn gốc.
- QC6 có12Hold vớiđiều kiện;Reworkđềnghị ởđúngnhãntrack3seq01,track5seq04 vàbướcIDtrack4/6seq03. Không tự sửa nhãn hoặc giả phêduyệt.
- present.pdf5slide hiệntrạng,ghi rõ chưa cóholdout vàchưa xácnhậncờsai;khôngảnhdữliệu. Bốn báo cáo cá nhân đượcgiữnguyên; cópersonal_evidence_pack.md đểthamchiếu.
- prelock_candidate_files.csv liệt kê đúngtệpđangthayđổi,bytes vàSHA-256;khôngstage/commit/push/tag. Gitlocal/remote cùngdde5f4593ad971e8929fba4b100971010e37de8c ởlầnđối chiếu này.

## Giới hạn và quyết định còn cần

Ba cờcalibration/sync/yaw giữHold vìbất đồng phépchiếu/proxy hoặc không đủbiếthướngvật. Cờđãxemmẫu khôngđồngnghĩađãchốtcảđoạn. T3 đạt cấu trúc, cònnhóm chấpnhận giới hạn vàquyết địnhkhóa. Không gán cờsai đểđủslide.

User trướcđây yêu cầu khôngtạo taglock-d27 vàchưacommit/push;quyềnmới chođúngbộhồsơ này chưađược xácnhận. Không dùngnhầm tagtạiHEADcũ đểvượtT4. Khiđượcphép, phải tạo commit chứaT1–T3 hiện tại, tạo tag đúngcommit,pushbranch/tag,xácminh remote,rồi mới xửlýholdoutmộtlần theođề. Không forcepush hoặc retag.

## Sau khi khóa hợp lệ

Holdout chưađọc hoặcgiảinén. Chỉ saukhiđượcphép vàlockremoteđãxácminh mới xửlýsequence05,chạy scriptgốc mộtlần,giữnguyênngưỡng vàlưu biênnhận. Tiếpđó cậpnhật kếtquảthật vàoPDF/QC/báocáo. Bốnngười tựhoànthiện cácmục cánhân/Exit ticket vàtựnộpLMS.
