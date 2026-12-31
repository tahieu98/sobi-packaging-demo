# Bàn giao bản demo HTML Sobi

[Order 94 · Thử duyệt hồ sơ sản phẩm](order-94/index.html) · [Quy chuẩn và ảnh Publisher](harness/17-order-94.md). HTML, CSS và JS độc lập dùng dữ liệu mẫu, không gọi AI hay WordPress. Giữ nguyên cửa hàng.

> [Order 4 · Ảnh theo lựa chọn và nhãn kích thước](harness/16-order-4-gallery.md) cập nhật cách gán ảnh cho từng dòng và khoảng cách nhãn trên điện thoại, máy tính bảng và PC.

> [Order 2 · Cấu hình cột, kích thước và báo giá](order-2-products.md) thay thế hướng dẫn trước đây về thứ tự các chiều, hiển thị CSH và bảng giá.

**[Order 91 — Hộp CSH và túi SM](order-91.md)**. Bảng chọn theo thuộc tính, khóa tổ hợp không hợp lệ và đồng bộ biểu tượng phóng to trên 35 bài sản phẩm. Bản tĩnh lấy từ Laragon.

**[Giá theo mẫu và thông số tùy chỉnh](order-90/index.html)** · 25/12/2026. Chọn SM01 hoặc SM02 theo mã, kích thước hay định lượng. Giá minh họa tĩnh, không kết nối CMS. [Hướng dẫn WordPress](https://github.com/tahieu98/sobi-packaging/blob/main/docs/model-pricing.md).

**[Order 88 · Biên tập ảnh 2.8.0](order-88/index.html)** · Nhánh order-88 kế thừa order-87-local. Ba tệp HTML, CSS, JS dùng ảnh mẫu trong assets/media. Thử đổi đại diện, gỡ ảnh, đọc lại bản nháp và xem các lần gửi chung một ID. Tải lại trang sẽ đặt lại dữ liệu. Không kết nối CMS.

**[Order 83 · Minh họa Nhập theo tuyến](order-83/index.html)** · 23/12/2026. Ba tệp HTML, CSS và JS độc lập trong docs/order-83/ dùng dữ liệu giả, không đọc tệp, không lưu bản nháp thực và không gọi mạng. Không đổi trang cửa hàng. [Nguồn Desktop và nghiệm thu](https://github.com/tahieu98/sobi-packaging/blob/main/docs/order-83.md).

**[Order 82 · Publisher 1.1](https://github.com/tahieu98/sobi-packaging/blob/main/docs/order-82.md)** cập nhật xác thực ứng dụng Windows và Sobi Core trên hosting. Demo vẫn dùng bản xuất tĩnh. Không đặt biểu mẫu đăng nhập, mã PHP hoặc mật khẩu ứng dụng tại đây.

## Order 81 · Phạm vi bản HTML · 22/12/2026

[Sobi Publisher 1.0](https://github.com/tahieu98/sobi-packaging/tree/main/docs/local-wordpress-publisher) chạy trên máy quản trị và gửi dữ liệu đã duyệt đến WordPress. [Hồ sơ production](https://github.com/tahieu98/sobi-packaging/blob/main/go-live-process-details/09-sobi-publisher.md) ghi thay đổi trong Sobi Core. Repo này chỉ phục vụ HTML, CSS và JavaScript tĩnh. Không đưa API, khóa, bản nháp hay plugin PHP vào demo. Đợt này chỉ cập nhật tài liệu. Khi cần đồng bộ, xuất riêng các trang đã duyệt và kiểm tra URL, ảnh, bộ lọc, mục lục và hiển thị trên điện thoại.

Publisher đã xác thực kết nối production và đọc năm danh sách WordPress. Kết quả không đồng bộ nội dung vào HTML. Xem [biên bản go-live](https://github.com/tahieu98/sobi-packaging/blob/main/go-live-process-details/09-sobi-publisher.md).

Bản demo chạy ở GitHub Pages từ nhánh `main` của `tahieu98/sobi-packaging-demo`. Bản WordPress để phát triển và thử nghiệp vụ chạy trên Laragon tại `sobi-packaging.test`. Website phục vụ khách thật là `baobigiaysobi.vn` trên Mắt Bão. [Xem demo](https://tahieu98.github.io/sobi-packaging-demo/) · [Bản đồ hệ thống WordPress](https://github.com/tahieu98/sobi-packaging/blob/main/docs/system-map.md)

```mermaid
flowchart LR
    WP["WordPress · trang công khai được chọn"]
    Export["tools/export_demo.py"]
    Static["HTML theo tuyến, CSS, JS và media công khai"]
    Pages["GitHub Pages"]
    Browser["Form và bản tóm tắt thử trong trình duyệt"]
    WP -->|Xuất theo phạm vi| Export --> Static --> Pages --> Browser
```

| Cần tìm | Tệp và trách nhiệm |
| --- | --- |
| Trang và tuyến | `index.html` và các thư mục tuyến như `san-pham/`, `blog/`, `lien-he/`. Giữ liên kết tương đối để demo chạy ở đường dẫn con của GitHub Pages. |
| Kiểu hiển thị và media | `assets/css/base.css` dựng thành phần tĩnh, `assets/theme/` chứa tài nguyên theme Sobi đã xuất, `assets/media/` chứa media công khai. |
| Tương tác và dữ liệu | `assets/js/demo.js` xử lý form thử, tìm kiếm và tương tác tĩnh. `assets/js/data.js` lưu dữ liệu công khai. `assets/js/category-archive.js` xử lý bộ lọc danh mục. `assets/js/sobi.js` giữ các tương tác theme đã xuất. |
| Xuất và xem trước | `tools/export_demo.py` dùng HTTP `http://sobi-packaging.test/` và đường dẫn tệp mặc định XAMPP macOS. Trên Windows, đối chiếu biến `RUNTIME`/`THEME` với junction Laragon trước khi xuất. `--sync-quotes` dùng khi cần cập nhật giao diện công khai của danh sách mẫu, form, footer và chính sách. `tools/serve.py` chạy bản xem trước local. [Cách chạy](../README.md#mở-bản-demo) |
| [Schema và thị trường](https://github.com/tahieu98/sobi-packaging/blob/main/docs/schema-settings.md) | Sobi Core 1.5.0 lưu cấu hình trên từng website WordPress. Kiểm tra dữ liệu thực tế ở đúng tên miền. Bản xuất tĩnh không tự cập nhật khi quản trị viên lưu trong CMS. |
| Quản trị WordPress | Order 77–79 triển khai hộp thư báo giá, phân công, quyền đọc bảng Sheets và tab người nhận Telegram trong Sobi Core 1.3.3. Từ 1.4.0, plugin bổ sung cấu hình kết nối, giao qua Telegram và ghi nhận phân công vào bảng, thuộc riêng WordPress. Bản 1.4.1 sửa kết nối Telegram và chẩn đoán Sheets. Giao diện demo chỉ trình bày form và kết quả thử trong trình duyệt. [Hướng dẫn quản trị](https://github.com/tahieu98/sobi-packaging/blob/main/docs/quote-operations.md) |

Project Manager dùng demo để duyệt giao diện và tương tác công khai. Khi nghiệm thu quyền theo hồ sơ, lưu báo giá hoặc thông báo, chuyển sang bộ thử WordPress Laragon và biên bản production. AI đọc `AGENTS.md`, xem [phạm vi môi trường](production-boundary.md) rồi chọn đúng nguồn dữ liệu và phạm vi trước khi chạy exporter. Lượt cập nhật tài liệu này đối chiếu cấu trúc repo và hành vi form trong mã hiện có.

[Mẫu tương tác Order 87](order-87/index.html) · Mở trực tiếp trên nhánh order-87-local để thử đổi mã, kích thước và ảnh. Giữ riêng khỏi bộ xuất trang chính và GitHub Pages.
