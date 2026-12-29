# Order 91 — Quy cách sản phẩm Sobi

> [Order 2 · Cấu hình cột, kích thước và báo giá](order-2-products.md) thay thế hướng dẫn trước đây về thứ tự các chiều, hiển thị CSH và bảng giá.

Ngày 28/12/2026. Hai bài công khai từ Laragon được xuất vào [danh mục tĩnh](../san-pham/index.html), cùng chỉ mục tìm kiếm và bốn trang nhóm liên quan. Danh mục hiện có 35 sản phẩm. Các minh họa trong docs/order-87 và docs/order-90 giữ dữ liệu thử cũ.

- [Bộ hộp CSH](../san-pham/bo-hop-giay-kraft-ivory-co-quai-xach-csh/index.html) có 9 ảnh, 7 kích thước, 13 cặp giấy và cỡ, 26 tổ hợp tính cả màu ruy băng. Order 93 đồng bộ mã mẫu với chất liệu. Chọn CSH Kraft để khóa cỡ 11 × 6 × 11 cm. Chọn 26 × 12 × 20 cm để xem giấy 350 g/m², quai đen và hai màu nơ. Mỗi trường có sẵn một lựa chọn nền cam.
- [Túi SM họa tiết Noel](../san-pham/lab87-tui-hop-qua-tang-co-cua-so-mica/index.html) dùng một mã chung và hai cỡ. Giá để liên hệ.
- [Bài Kraft cũ](../san-pham/demo-tui-kraft-day-rong-cho-do-mang-di/index.html) dùng chung khung ảnh đã bỏ vòng trang trí. Nút phóng to có hai mũi tên 16 px.
- [Quy chuẩn và ảnh kiểm tra](harness/14-order-91.md). [Cấu hình CMS và phân tích tải](https://github.com/tahieu98/sobi-packaging/blob/main/docs/order-91.md).

Chạy `python tools/export_demo.py --sync-order-91` với Laragon và thư viện Beautiful Soup khi đã duyệt hai tuyến. Bộ xuất giữ trình xử lý báo giá tĩnh, làm mới phiên bản CSS/JS chung và dừng nếu danh mục phát sinh sản phẩm khác. Sau khi xuất kiểm tra lại liên kết, ảnh, giá và nội dung được duyệt. Dữ liệu mẫu không tự đồng bộ với hosting. Danh sách tư vấn lưu trên trình duyệt, không gửi đơn từ GitHub Pages.

Kiểm tra bằng `python tools/serve.py --port 4191`. Bản xuất đã kiểm tra 172 trang HTML và 18.188 tham chiếu tĩnh. Trình duyệt Chromium đã thử 26 lựa chọn CSH, hai kích thước SM, chuyển ảnh, phóng to, đóng bằng Escape, bảng báo giá và bộ lọc.
