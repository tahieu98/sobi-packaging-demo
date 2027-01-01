# Order 95 · Đối chiếu nguồn, tài liệu và ranh giới phát hành

Ngày 01/01/2027. Báo cáo này xác định nguồn chuẩn cho ba phiên bản Sobi Packaging và ghi lại các sai lệch đã kiểm tra giữa workspace, Laragon, GitHub và snapshot production.

## Kết luận nguồn chuẩn

| Phiên bản | Nguồn chuẩn | Trạng thái | Quy tắc đồng bộ |
|---|---|---|---|
| Demo WordPress local | `G:/laragon/www/sobi-packaging` → `sobi-packaging/backend/plugins` và `frontend/themes` | Core 1.8.2, child theme 1.0.0. Hai thư mục mã trong workspace khớp 100% theo SHA-256 | Sửa mã ở workspace, kiểm thử Laragon, sau đó chép có chọn lọc vào checkout GitHub |
| Demo tĩnh | `sobi-packaging-demo` | HTML/CSS/JS độc lập, không CMS/API/credential | Chỉ xuất giao diện và dữ liệu công khai đã duyệt. Không chép PHP, DB hoặc nội dung riêng tư |
| Go-live production | `sobi-packaging-go-live/website` | Snapshot từ hosting Mắt Bão/Plesk. Core 1.8.1 tại thời điểm tải, child theme 1.0.0 | Giữ như bằng chứng production. Không dùng snapshot này để ghi đè local hoặc demo. Phát hành mới phải qua backup, phạm vi tệp và kiểm tra rollback |
| GitHub WordPress | `sobi-packaging-github` | Checkout `main`, tài liệu và mã public-safe | Là bản phát hành có kiểm soát của demo WordPress. Chỉ đẩy sau khi kiểm thử và kiểm tra diff |

## Kết quả đối chiếu

- `G:/laragon/www/sobi-packaging/wp-content/plugins/sobi-core` và `sobi-packaging/backend/plugins/sobi-core` có 52 tệp, 0 đường dẫn khác nhau.
- `G:/laragon/www/sobi-packaging/wp-content/themes/sobi-flatsome` và `sobi-packaging/frontend/themes/sobi-flatsome` có 115 tệp, 0 đường dẫn khác nhau.
- Git checkout WordPress chứa cùng mã logic với workspace sau khi chuẩn hóa xuống dòng. Các khác biệt byte còn lại chỉ thuộc nhóm font/ảnh đã xuất và không được tự động thay vì chưa có quyết định phát hành media.
- Snapshot go-live có Core 1.8.1 và thiếu phần `product_specs` của Publisher REST có trong Core 1.8.2. Đây là sai lệch phiên bản có chủ ý theo thời điểm production, không phải lỗi cần sửa ngược.
- Không có bằng chứng an toàn để đồng bộ database, `uploads`, `wp-config.php`, log, backup, khóa hoặc dữ liệu báo giá vào GitHub.

## Lọc tài liệu trùng lặp

Giữ một bản chuẩn ở workspace và một bản đã chọn trong checkout repo. Các bản sao chỉ dùng làm bằng chứng theo mốc Order hoặc snapshot production. Không xóa các thư mục lịch sử `sobi-publisher-lab`, `sobi-packaging-comprehensive` và `go-live-process-details` vì chúng chứa test input, biên bản hoặc rollback evidence. Tài liệu mới phải trỏ về bản chuẩn thay vì sao chép toàn bộ cây thư mục.

### Quy tắc đặt tài liệu

- Tài liệu kiến trúc và vận hành dùng `sobi-packaging/docs/`.
- Quy chuẩn giao diện dùng `sobi-harness-web-design/` và bản chọn ở `sobi-packaging-github/docs/harness/`.
- Hồ sơ production dùng `go-live-process-details/` và bản đồng bộ trong repo WordPress/go-live.
- Demo tĩnh chỉ giữ tài liệu giới hạn HTML/CSS/JS và liên kết tới hồ sơ WordPress. Không nhúng tài liệu CMS nội bộ.

## Phạm vi chưa làm tự động

Không tự xóa file trùng trong các thư mục lịch sử, không thay mã hosting trực tiếp và không nhập dữ liệu production vào Laragon. Việc phát hành Core 1.8.2 lên production cần một order riêng có backup và xác nhận rollback.

## Kiểm tra lặp lại

```text
git -C sobi-packaging-github status --short --branch
git -C sobi-packaging-demo status --short --branch
git -C sobi-packaging-go-live status --short --branch
```

Khi thay mã, so sánh đường dẫn tương đối và SHA-256 sau khi bỏ khác biệt CRLF/LF. Chạy test PHP/JS của workspace trước khi push. Demo tĩnh phải kiểm tra HTTP route, link nội bộ và responsive smoke test.
