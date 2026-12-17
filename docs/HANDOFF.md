## 2026-12-17 — Pull + kiểm Play (không sửa code)

- Pull fast-forward 1 commit (workflow tự cập nhật phiên bản). Duy-Viber đã mới (5a2805f có trên máy). keys-admin ok. Không có phiên con.
- `play-check` (chạy 3 lần liên tiếp, ổn định): 14/15 khớp. **Wallrobe lệch**: thẻ web ghi v1.0.2 (workflow tự nâng 1.0.0 → 1.0.1 ngày 14/12, → 1.0.2 ngày 15/12) nhưng trang Play công khai hiện trả v1.0.0. Chưa rõ nguyên nhân (bản bị gỡ/rollback? trang Play lệch vùng?). KHÔNG chạy `--apply` vì sẽ hạ phiên bản trên web.
- Chờ user: kiểm Play Console xem Wallrobe production đang là bản nào, rồi quyết hạ thẻ về v1.0.0 hay giữ. Các mục chờ user cũ (ghi quảng cáo/mua trong app, link chính sách quyền riêng tư) vẫn còn.
- Chưa kiểm tay trên điện thoại thật.

## 2026-12-13 (5) — Chốt phiên

- Đã đẩy hết: web (trang chủ mới, `tools/play-status.py`, workflow Play status chạy thử success), Duy-Viber@5a2805f (skill `store-website` luật viết mới, bin `play-check`, `vb-sync pull` tự link bin; plugin 2.11.0).
- Máy kia: `/duy-viber:pull` (tự link `play-check`); nếu thiếu lệnh thì `git pull` trong `~/DuyDevStore/Duy-Viber`. Workflow tự commit phiên bản → pull trước khi sửa web.
- Chưa kiểm tay trên điện thoại thật (chỉ Chrome headless 1280 px + iframe 390 px). CSS cũ `.stats/.steps/.marquee/.hint` còn sót, chưa dọn.
- Chờ user: hai góp ý của agent người lạ (ghi "có quảng cáo / mua trong app", link chính sách quyền riêng tư từng app); khi issue "Play status" xuất hiện (app mới lên Play) → bảo Claude chuyển thẻ.

## 2026-12-13 (4) — Tự kiểm trạng thái Play

- `tools/play-status.py` + `tools/apps.json` (15 app, package id lấy từ code từng repo). Lệnh `play-check` nằm trong Duy-Viber 2.11.0 (`plugins/duy-viber/bin/play-check`); `vb-sync pull` tự link vào `~/.local/bin` trên mọi máy. Chạy 13/12: 5 live khớp, 10 app chưa công khai (404) đúng là ở "Sắp ra mắt".
- Workflow `.github/workflows/play-status.yml` đã cài + chạy thử 13/12 trên GitHub: success, 15/15 khớp, không mở issue. Chạy 9:00 VN hằng ngày; tự commit khi phiên bản đổi (nhớ `git pull` trước khi sửa web), mở issue "Play status: web cần cập nhật" khi app mới lên Play.
- User quyết 13/12: FitVibe, Shiba Wallet GIỮ trong "Sắp ra mắt".

## 2026-12-13 (3) — Mô tả trang nhà phát triển trên Play

- User đã cập nhật mô tả thương hiệu (≤140 ký tự) ở Play Console, cùng ý với tiêu đề web:
  - EN: "Free Android apps that make your phone prettier, more fun and easier to use. Found a bug or have an idea? Just email us."
  - VI: "Ứng dụng Android miễn phí giúp điện thoại của bạn đẹp hơn, vui hơn, tiện hơn. Gặp lỗi hay có góp ý? Cứ gửi mail cho mình."
- Đổi câu tiêu đề web thì sửa cả mô tả này cho khớp.
- User xác nhận 13/12: ảnh tiêu đề `img/studio-header-4096.jpg` + biểu tượng `img/studio-icon-512.png` đã lên Play. Trang nhà phát triển Play coi như xong (tên, icon, ảnh tiêu đề, mô tả, web).
- Việc còn lại: Beauty Camera / Block Flash / Sound Troll / Wallrobe 1.1.0 lên production → chuyển từ "Sắp ra mắt" thành thẻ đầy đủ, lấy phiên bản từ trang Play; FitVibe/Shiba Wallet chờ user quyết; hai góp ý (ghi quảng cáo/mua trong app, link PP từng app) chờ user.

## 2026-12-13 (2) — Viết lại trang chủ cho người lạ (đã push, user duyệt)

- Sửa lần 2 (user chê "App nhỏ ???"): tiêu đề "Make your phone prettier / more fun / easier to use" — "Cho điện thoại của bạn đẹp hơn / vui hơn / tiện hơn"; rà lại mọi tagline, footer, meta; luật "không tự hạ thấp" thêm vào CLAUDE.md + skill.

- Luật viết mới (user chốt): không số đếm nội dung app (theme/style/bộ/ngôn ngữ), không ô số to (18 ngôn ngữ, 805 test đã bỏ), không thanh tiến trình, không chữ công nghệ. Ghi ở `CLAUDE.md` repo này + skill `duy-viber:store-website`.
- `index.html`: hero "Small apps for / App nhỏ cho …", 5 app live hiện đủ với nhãn "Bản mới nhất trên Google Play · vX" (khớp Play 13/12) và nút có logo Google Play. 10 app chưa live gom vào khối `<details id="soon">` "Sắp ra mắt", đóng mặc định, menu "Sắp ra mắt" mở sẵn khối.
- Xoá trang `gomo/` (Play chỉ trỏ về trang gốc). Ảnh bìa + icon GoMo chuyển sang `img/gomo-cover.jpg`, `img/gomo-icon.png`.
- Kiểm: Chrome headless 1280 px EN + iframe 390 px VI, không tràn ngang. Một agent đóng vai người lạ đã đọc trang cũ và góp ý; các góp ý đó đã đưa vào bản này.
- CSS cũ của `.stats/.steps/.marquee/.hint` còn sót (không dùng), dọn sau.

## 2026-12-13 — Pull trên máy công ty, kiểm tên Play

- Repo đã khớp origin/main, không có phiên con cần khôi phục, `keys-admin` ok.
- Trang Play công khai (GoMo, DinoWar) giờ hiện **Dzuy Dev Studio** (15 lần); còn 2 chỗ "PHẠM ĐỨC DUY" (có thể là tên pháp lý/địa chỉ nhà phát triển, không phải tên hiển thị). Mục 1 của danh sách 10/12 coi như xong phần tên; biểu tượng trang nhà phát triển + trang web ở Play Console vẫn chờ user xác nhận.
- **Ảnh tiêu đề trang nhà phát triển xong**: `img/studio-header-4096.jpg` (4096×2304, JPEG q80, ~850 KB — Play giới hạn 1 MB). Cáo neon đeo tai nghe đang bay lên, nằm giữa, hai bên là nền tối để Play cắt trên điện thoại. Muse tự phóng lên 4096 nên soi 100% hơi mềm, không vỡ. Chờ user tải lên Play Console → Trang nhà phát triển → Ảnh tiêu đề. Chat Muse: "Create neon fox game banner".
- Mẹo muse-cli khi MCP muse tắt: `--chat <url thread>` không gửi vào thread cũ mà chỉ trả câu cuối; `--media` không kèm tên chat thì lấy chat chính (ảnh/video cũ). Luôn dùng `--new-thread`, rồi `--media "<tên chat>" --download`.
- Việc kế tiếp giữ nguyên danh sách 10/12 (Beauty Camera, ô thống kê, v.v.).

# HANDOFF — duyhelloworld.github.io (web cửa hàng Dzuy Dev Studio)

## 2026-12-11 — Xác minh Search Console cho trang nhà phát triển Play

- `95c1378` — thêm `googlef88a9ac2e9a8b6e4.html` ở gốc (xác minh tiền tố URL `https://duyhelloworld.github.io/`). Đã live, HTTP 200. **Không xoá file này** — xoá là Search Console mất xác minh.
- User báo 11/12 đã đổi tên nhà phát triển ở Play Console thành Dzuy Dev Studio; trang Play công khai (GoMo) lúc đó vẫn hiện "PHẠM ĐỨC DUY" — chờ Google cập nhật, kiểm lại bằng `curl` trang details. Biểu tượng trang nhà phát triển: chưa xác nhận.
- Chờ user: bấm Xác minh trong Search Console, rồi lưu lại trang web ở Play Console. Việc còn lại giữ nguyên như mục 10/12 bên dưới.

## 2026-12-10 — Tình trạng thật các app + tên/icon store mới

**Đã làm (đã đẩy lên Pages).**
- `c8de34a` — `index.html` theo tình trạng thật: 5 app trên Play (GoMo, Wallrobe, DinoWar v1.2.0, Edge Control Center v1.1.3, Live Wallpaper 4K), Beauty Camera chờ duyệt, Block Flash + Sound Troll thử nghiệm kín, mục "Đang làm" thêm iOS All in One, GigaBack, DocNest, TripNote. Ô thống kê "app trên Google Play" = 5.
- `3e26f67` — tên store **Dzuy Dev Studio** (trước: Dzuy Phạm Store) ở `index.html` + `gomo/index.html`; logo đầu trang, favicon, apple-touch-icon, ảnh chia sẻ dùng con cáo neon (dáng ngồi B0, Muse). Nguồn Muse: https://muse.ai/thread/fe2c38aa-f2b8-4f87-a64c-4abc44976abc
- Kiểm: chụp Chrome headless 390 px + 1280 px, EN + VI, không lỗi JS; trang live đúng sau ~1 phút. Trạng thái lấy từ Play Console (track) + trang Play công khai (5 app).

**Việc phải làm (theo thứ tự).**
1. **Play Console — user tự làm** (Play API không đổi được): Cài đặt → Tài khoản nhà phát triển → đổi tên "PHẠM ĐỨC DUY" → `Dzuy Dev Studio`; Trang nhà phát triển → Biểu tượng = `img/studio-icon-512.png` (512×512 PNG). Xong thì xác nhận để web và Play khớp tên.
2. **Ảnh tiêu đề trang nhà phát triển 4096×2304** — chưa có. Cho Muse vẽ cáo B0 khung ngang (palette tím/xanh ngọc/hồng/vàng của store, không chữ); đề xuất dùng dáng "bay lên" (B3) cho khung ngang.
3. **Beauty Camera**: Console ghi production 1.2.3 (vc9) 100% nhưng trang Play vẫn 404 ở US/VN/IN/BR → đang chờ Google duyệt. Khi trang Play lên: đổi thẻ từ "đang chờ duyệt" sang "trên Google Play · v1.2.3", thêm nút Google Play, `data-step="4"`, tăng ô thống kê 5 → 6.
4. **Block Flash / Sound Troll** lên production → chuyển thẻ + tăng số ở ô thống kê. **Wallrobe 1.1.0** (đang ở alpha) lên production → đổi `v1.0.0` → `v1.1.0` ở thẻ.
5. Ô **18 ngôn ngữ** và **805 test tự động** ở `.stats` là số cũ, chưa đếm lại — đếm lại hoặc bỏ (nếu chỉ đúng cho GoMo thì không để ở trang chung).
6. **FitVibe, Shiba Wallet**: không có commit code từ 9/2026. User quyết: giữ ở "Đang làm", đánh dấu tạm dừng, hay bỏ khỏi trang.
7. Icon **GigaBack** trong thẻ lấy từ `console-pack/img/icon-512.png` — user liếc lại xem có đúng icon hiện tại không.
8. Mỗi khi app đổi trạng thái: lấy từ Play Console (`get_releases`) + `curl` trang `play.google.com/store/apps/details?id=<pkg>` (200 = công khai, 404 = chưa); cập nhật `index.html` rồi chờ user nói ok mới push (skill `duy-viber:store-website`).

**Chưa làm / chưa kiểm tay.** Chưa xem trang trên điện thoại thật (chỉ iframe 390 px). Chưa chỉnh `gomo/` ngoài việc đổi tên store. Hai thẻ "Đang làm" DocNest, TripNote chưa có icon thật (đang dùng chữ cái).

**Máy kia chỉ cần**: `git pull` rồi `vb-pull-all` (repo này đã có HANDOFF nên được quét). Repo public (Pages) — không ghi khoá, email hay đường dẫn máy vào file này.
