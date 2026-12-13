# CLAUDE.md — web cửa hàng Dzuy Dev Studio

Repo public (GitHub Pages). Luật đầy đủ: skill `duy-viber:store-website`. Tóm tắt luật viết (chốt 2026-12-13):

- **Viết cho người lạ chưa biết gì về studio.** Câu chữ cuốn hút, đúng trọng tâm: app làm gì cho người xem,
  miễn phí không, cài ở đâu, báo lỗi ở đâu. Không khoe.
- **Không tự hạ thấp**: không viết "app nhỏ", "small apps", "app vặt", "thử nghiệm cho vui". Nói điều người dùng
  nhận được ("Cho điện thoại của bạn đẹp hơn / vui hơn / tiện hơn"). Bản tiếng Việt viết như người Việt nói, không
  dịch từng chữ từ tiếng Anh, và không trộn tiếng Anh khi đã có từ Việt ("studio độc lập", không "studio indie").
- Không hứa điều chưa kiểm ("một chạm", "không quảng cáo", "nhanh nhất"): tra app hoặc trang Play trước.
- **Không ghi số đếm nội dung app**: số theme, style, bộ hình nền, sticker, ngôn ngữ, giao diện… Các số này đổi
  theo từng bản nên web rất dễ lệch với app. Chips chỉ ghi loại app và một điểm nổi bật, không kèm số.
- **Không ô số to, không số khoe**: số app, test tự động, lượt cài, traffic. Không thanh tiến trình. Không chữ công nghệ
  (Kotlin, Compose, Unity, AI pair-coding).
- **Phiên bản trên thẻ** = bản mới nhất trên Google Play, lấy từ trang Play công khai
  (`curl -s -A 'Mozilla/5.0' "https://play.google.com/store/apps/details?id=<pkg>&hl=en"`, rồi tìm `[[["x.y.z"]]`).
- **App đang live** thì hiện đủ thẻ: ảnh bìa, icon, tagline, chips, nút có logo Google Play. **App chưa live** gom
  trong khối `<details id="soon">` "Sắp ra mắt", mỗi app một dòng kèm nhãn trạng thái bằng chữ, không ghi phiên bản.
- Không có trang riêng cho từng app (trang `gomo/` đã xoá 2026-12-13). Chỉ làm khi user yêu cầu rõ.
- Mọi chữ có hai bản: tiếng Anh trong thẻ, tiếng Việt trong `data-vi`.
- Không xoá `googlef88a9ac2e9a8b6e4.html` (xác minh Search Console). Không sửa `app-ads.txt`.
- Không ghi khoá, email cá nhân mới hay đường dẫn máy vào repo này.

## Kiểm trạng thái Play tự động

- `python3 tools/play-status.py` (mọi máy: lệnh `play-check` của Duy-Viber, `vb-sync pull` tự link): so 15 app trong `tools/apps.json` với trang Play công khai.
  `--apply` sửa phiên bản lệch trên thẻ live; app mới lên Play mà còn ở "Sắp ra mắt" thì chỉ báo (thẻ cần ảnh bìa, tagline).
  Thoát 1 khi web lệch Play. App mới → thêm vào `tools/apps.json`.
- `.github/workflows/play-status.yml` chạy 9:00 VN mỗi ngày: tự commit phiên bản mới, mở issue "Play status: web cần cập nhật"
  khi có app cần chuyển thẻ, tự đóng khi khớp. Claude không được ghi `.github/workflows` — sửa workflow thì đưa user lệnh tự chạy.
