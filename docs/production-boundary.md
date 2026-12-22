# Phân biệt demo HTML và website production

## Order 81 · Công cụ publishing chạy cục bộ

Đề án desktop REST và production audit được ghi trong [Sobi Local Publisher trên repo WordPress](https://github.com/tahieu98/sobi-packaging/tree/main/docs/local-wordpress-publisher). App dự kiến chỉ cập nhật WordPress draft/review. Repo demo không kết nối hosting CMS. Muốn cập nhật demo cần chọn, xuất và review HTML riêng theo phạm vi. Order 81 chưa đồng bộ dữ liệu demo.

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
