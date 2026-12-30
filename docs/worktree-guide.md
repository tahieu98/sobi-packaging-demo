# Git và worktree demo

> [Order 4 · Ảnh theo lựa chọn và nhãn kích thước](harness/16-order-4-gallery.md) cập nhật cách gán ảnh cho từng dòng và khoảng cách nhãn trên điện thoại, máy tính bảng và PC.

> [Order 2 · Cấu hình cột, kích thước và báo giá](order-2-products.md) thay thế hướng dẫn trước đây về thứ tự các chiều, hiển thị CSH và bảng giá.

**[Order 88 · Biên tập ảnh 2.8.0](order-88/index.html)** · Nhánh order-88 kế thừa order-87-local. Ba tệp HTML, CSS, JS dùng ảnh mẫu trong assets/media. Thử đổi đại diện, gỡ ảnh, đọc lại bản nháp và xem các lần gửi chung một ID. Tải lại trang sẽ đặt lại dữ liệu. Không kết nối CMS.

**[Order 83 · Minh họa Nhập theo tuyến](order-83/index.html)** · 23/12/2026. Ba tệp HTML, CSS và JS độc lập trong docs/order-83/ dùng dữ liệu giả, không đọc tệp, không lưu bản nháp thực và không gọi mạng. Không đổi trang cửa hàng. [Nguồn Desktop và nghiệm thu](https://github.com/tahieu98/sobi-packaging/blob/main/docs/order-83.md).

## Production boundary · 16/12/2026

Checkout hiện tại phát hành từ main. Nhánh local lịch sử order-63 được giữ, không tạo worktree mới trong đợt tài liệu. [Phân biệt demo và hosting](production-boundary.md) · [Hồ sơ production đầy đủ](https://github.com/tahieu98/sobi-packaging/tree/main/go-live-process-details).

Đồng bộ dữ liệu production về demo chỉ thực hiện bằng bản xuất công khai có phạm vi được duyệt; không lấy SQL, credentials, GA4, private files hoặc cấu hình server. Main của hai repo có luồng phát hành riêng.

Order 77–79 cập nhật tài liệu về ranh giới chức năng. [Bản đồ cấu trúc demo](project-map.md). Giao diện quản trị và job Sheets → Telegram được duy trì trong repo WordPress. [Mã và hướng dẫn Order 77](https://github.com/tahieu98/sobi-packaging/blob/main/docs/order-77.md)
