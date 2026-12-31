# Phân biệt demo HTML và website production

[Order 94 · Thử duyệt hồ sơ sản phẩm](order-94/index.html) · [Quy chuẩn và ảnh Publisher](harness/17-order-94.md). HTML, CSS và JS độc lập dùng dữ liệu mẫu, không gọi AI hay WordPress. Giữ nguyên cửa hàng.

**[Order 91 — Hộp CSH và túi SM](order-91.md)**. Bảng chọn theo thuộc tính, khóa tổ hợp không hợp lệ và đồng bộ biểu tượng phóng to trên 35 bài sản phẩm. Bản tĩnh lấy từ Laragon.

**[Giá theo mẫu và thông số tùy chỉnh](order-90/index.html)** · 25/12/2026. Chọn SM01 hoặc SM02 theo mã, kích thước hay định lượng. Giá minh họa tĩnh, không kết nối CMS. [Hướng dẫn WordPress](https://github.com/tahieu98/sobi-packaging/blob/main/docs/model-pricing.md).

**[Order 88 · Biên tập ảnh 2.8.0](order-88/index.html)** · Nhánh order-88 kế thừa order-87-local. Ba tệp HTML, CSS, JS dùng ảnh mẫu trong assets/media. Thử đổi đại diện, gỡ ảnh, đọc lại bản nháp và xem các lần gửi chung một ID. Tải lại trang sẽ đặt lại dữ liệu. Không kết nối CMS.

**[Order 83 · Minh họa Nhập theo tuyến](order-83/index.html)** · 23/12/2026. Ba tệp HTML, CSS và JS độc lập trong docs/order-83/ dùng dữ liệu giả, không đọc tệp, không lưu bản nháp thực và không gọi mạng. Không đổi trang cửa hàng. [Nguồn Desktop và nghiệm thu](https://github.com/tahieu98/sobi-packaging/blob/main/docs/order-83.md).

**[Order 82 · Publisher 1.1](https://github.com/tahieu98/sobi-packaging/blob/main/docs/order-82.md)** cập nhật xác thực ứng dụng Windows và Sobi Core trên hosting. Demo vẫn dùng bản xuất tĩnh. Không đặt biểu mẫu đăng nhập, mã PHP hoặc mật khẩu ứng dụng tại đây.

## Order 81 · Phạm vi bản HTML · 22/12/2026

[Sobi Publisher 1.0](https://github.com/tahieu98/sobi-packaging/tree/main/docs/local-wordpress-publisher) chạy trên máy quản trị và gửi dữ liệu đã duyệt đến WordPress. [Hồ sơ production](https://github.com/tahieu98/sobi-packaging/blob/main/go-live-process-details/09-sobi-publisher.md) ghi thay đổi trong Sobi Core. Repo này chỉ phục vụ HTML, CSS và JavaScript tĩnh. Không đưa API, khóa, bản nháp hay plugin PHP vào demo. Đợt này chỉ cập nhật tài liệu. Khi cần đồng bộ, xuất riêng các trang đã duyệt và kiểm tra URL, ảnh, bộ lọc, mục lục và hiển thị trên điện thoại.

Lần kiểm tra production ngày 22/12/2026 đã xác thực khóa Publisher và đọc năm danh sách CMS. Bằng chứng, số lượng và giới hạn nằm trong [biên bản hosting](https://github.com/tahieu98/sobi-packaging/blob/main/go-live-process-details/09-sobi-publisher.md). Nội dung chưa được xuất lại vào repo demo trong lượt kiểm tra này.

**Schema và thị trường · 21/12/2026.** Kiểm tra cấu hình doanh nghiệp trong [WordPress](https://github.com/tahieu98/sobi-packaging/blob/main/docs/schema-settings.md) và đối chiếu JSON-LD trên tên miền đang nghiệm thu. GitHub Pages phục vụ tệp tĩnh. Thay đổi trong Sobi Core 1.5.0 không tự xuất lại HTML demo.

**Điều phối báo giá.** Lần kiểm tra trên WordPress ngày 18/12/2026 ghi nhận luồng tự động đang tắt. [Hướng dẫn cho quản trị viên](https://github.com/tahieu98/sobi-packaging/blob/main/docs/quote-operations.md). Bộ thử hai chat và nút xác nhận giao chỉ có trong WordPress.

Cập nhật 17/12/2026. Website thật **https://baobigiaysobi.vn/** chạy WordPress trên Mắt Bão/Plesk và lưu DB/media trên hosting. Repo này phục vụ **HTML/CSS/JS tĩnh** tại https://tahieu98.github.io/sobi-packaging-demo/. Order 76 triển khai GA4/GTM riêng trên production. Demo không tải vùng chứa GTM hoặc gửi sự kiện vào tài sản GA4 production.

| Thao tác | Website thật | Repo demo này |
| --- | --- | --- |
| Lưu sản phẩm, danh mục, Blog | WordPress ghi DB hosting | Không có WordPress/DB; phải xuất lại tệp theo phạm vi |
| Sitemap mới khi CMS đổi | WordPress/Sobi sinh động theo điều kiện SEO | Không suy ra trạng thái GSC production từ HTML demo |
| GA4/GSC, robots, MU plugin | Cấu hình production riêng | Không tự sao chép mã đo lường hoặc cấu hình server vào đây |
| Điều phối yêu cầu báo giá (Order 77–79) | CMS giao từng yêu cầu, quản lý người nhận Telegram và cấp quyền xem bảng BaoGia nội bộ. Đồng bộ Sheets → Telegram chạy khi kết nối đã được cấu hình. | Hiển thị form công khai với bản tóm tắt thử trong trình duyệt |
| Cập nhật main | Cần quy trình phát hành WordPress riêng | GitHub Pages dựng lại bản static |
| Restore nội dung | Backup production đúng thời điểm | Không dùng demo để thay database thật |

Đợt v8/v9 đã triển khai migration, domain/DNS, PositiveSSL, GA4/GSC và crawler trên hosting. Order 73 kiểm tra danh mục/menu/sitemap. Audit sau đó xác nhận Hộp giấy cứng term 88 đã ghi trên DB hosting và tự vào XML sau khi có sản phẩm. Kết quả này không có nghĩa route/content mới đã được xuất sang demo.

[Toàn bộ hồ sơ go-live trong repo WordPress](https://github.com/tahieu98/sobi-packaging/tree/main/go-live-process-details) · [Quy chuẩn sau go-live](harness/09-production-go-live.md) · [Hướng dẫn cấu trúc và worktree](worktree-guide.md)

Khi cần đổi giao diện/demo, xác nhận nguồn Laragon hoặc nguồn công khai đã duyệt trước khi chạy exporter. Giữ gallery, tỷ lệ ảnh, menu, trạng thái empty, bộ lọc và mục lục theo harness. Không tải secret, SQL, kho báo giá, runtime PHP hoặc plugin có giấy phép vào repo static.

Đợt này cập nhật tài liệu, không tái xuất HTML, thay CSS/JS, thêm danh mục demo hoặc đổi dữ liệu production. Kiểm tra tài liệu không được mô tả thành nghiệm thu lại toàn bộ giao diện.
