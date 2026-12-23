# 09 · Quy chuẩn giao diện và dữ liệu sau go-live

**[Order 83 · Minh họa Nhập theo tuyến](../order-83/index.html)** · 23/12/2026. Ba tệp HTML, CSS và JS độc lập trong docs/order-83/ dùng dữ liệu giả, không đọc tệp, không lưu bản nháp thực và không gọi mạng. Không đổi trang cửa hàng. [Nguồn Desktop và nghiệm thu](https://github.com/tahieu98/sobi-packaging/blob/main/docs/order-83.md).

**[Order 82 · Publisher 1.1](https://github.com/tahieu98/sobi-packaging/blob/main/docs/order-82.md)** cập nhật xác thực ứng dụng Windows và Sobi Core trên hosting. Demo vẫn dùng bản xuất tĩnh. Không đặt biểu mẫu đăng nhập, mã PHP hoặc mật khẩu ứng dụng tại đây.

## Order 81 · Phạm vi bản HTML · 22/12/2026

[Sobi Publisher 1.0](https://github.com/tahieu98/sobi-packaging/tree/main/docs/local-wordpress-publisher) chạy trên máy quản trị và gửi dữ liệu đã duyệt đến WordPress. [Hồ sơ production](https://github.com/tahieu98/sobi-packaging/blob/main/go-live-process-details/09-sobi-publisher.md) ghi thay đổi trong Sobi Core. Repo này chỉ phục vụ HTML, CSS và JavaScript tĩnh. Không đưa API, khóa, bản nháp hay plugin PHP vào demo. Đợt này chỉ cập nhật tài liệu. Khi cần đồng bộ, xuất riêng các trang đã duyệt và kiểm tra URL, ảnh, bộ lọc, mục lục và hiển thị trên điện thoại.

Cập nhật 16/12/2026 từ v8/Order 72, v9/Order 73 và kiểm tra live chỉ đọc. [Hồ sơ production](https://github.com/tahieu98/sobi-packaging/blob/main/go-live-process-details/README.md) phân biệt bước đã triển khai, bằng chứng và hạng mục còn mở.

## Schema và thị trường · 21/12/2026

[Sobi Core 1.5.0](https://github.com/tahieu98/sobi-packaging/blob/main/docs/schema-settings.md) lưu cấu hình trong WordPress của từng môi trường. Kiểm tra thị trường Việt Nam và ngôn ngữ tư vấn Tiếng Việt trong JSON-LD của website thật. Đối chiếu HTML `lang="vi-VN"` và Open Graph `vi_VN`. Bản HTML tĩnh chỉ dùng để duyệt giao diện. Màn hình quản trị và thao tác lưu cần nghiệm thu trong WordPress.

## Nguồn và môi trường

Website thật `https://baobigiaysobi.vn/` dùng database/media của hosting Mắt Bão. Laragon `http://sobi-packaging.test/` là môi trường phát triển riêng, noindex; demo GitHub Pages là bản HTML xuất theo mốc. Không dùng thiếu nội dung trên demo để kết luận production chưa lưu, hoặc dùng snapshot local để ghi đè nội dung production.

Mỗi lần giao việc ghi: URL/môi trường, kiểu trang, thành phần, dữ liệu nguồn, tệp mã, tiêu chí trước/sau và phạm vi đồng bộ. Nếu chỉ sửa tài liệu, giữ nguyên HTML/CSS/JS và dữ liệu CMS. Nếu sửa giao diện, đối chiếu cả trang công khai và trình biên tập tương ứng; ghi rõ phần nào chỉ đọc, phần nào đã qua chu kỳ lưu.

## Danh mục động và các trạng thái

| Thành phần | Nguồn thiết kế/dữ liệu | Tiêu chí nghiệm thu |
| --- | --- | --- |
| Nút Danh mục desktop/mobile | Cây WooCommerce `product_cat`, thumbnail và nhãn ACF | Term mới đúng thứ tự/cấp, tab và liên kết đúng URL; không cần thêm vào nav menu doanh nghiệp |
| Nhóm Sản phẩm trên footer | Danh sách liên kết chọn trước trong template | Không cam kết tự liệt kê mọi term mới; cập nhật có chủ đích khi yêu cầu |
| Archive mặc định | Tên term, mô tả, dữ liệu mẫu, toolbar và bộ lọc | H1 đúng tên, số mẫu đúng, giữ vị trí CTA và cấu trúc khung; không tạo sản phẩm giả để lấp chỗ trống |
| Archive chưa có mẫu | Khung hiện hành và thông báo “Chưa có mẫu trong danh mục” | Vẫn truy cập và đọc được, không xuất hiện thẻ hỏng; khi có mẫu thì tự chuyển sang danh sách |
| Danh mục có UX Block | `_sobi_category_block_id` trỏ block công khai | Giữ section native và lối biên tập Builder, không chép nội dung sang template cố định |
| Bài SEO danh mục | Tiêu đề/thân bài trong term meta | Giữ Classic Editor/TinyMCE Visual/Code, bảng/mục lục và chiều rộng theo khung nội dung |
| Bộ lọc | Cấu hình term Tự động/Kế thừa/Tùy chỉnh và sản phẩm trong nhánh | Chỉ hiện lựa chọn hợp lệ, đúng giá trị/nhãn; trạng thái rỗng không vỡ layout |

Giữ quy chuẩn đã duyệt: tím `#2d1947`, cam thương hiệu `#f26921`, font và khoảng cách theo chương 01–04; không lấy hoạt động go-live làm lý do tự đổi màu, typography, grid hoặc breakpoint. Bản migration giữ layout, ID và liên kết CMS; lần audit này không tạo biến thể thiết kế mới.

## Hiển thị khác với index

Một danh mục có thể hiện ở menu và frontend nhưng chưa đủ nội dung để vào sitemap. Danh mục hoàn toàn rỗng được noindex; mô tả/bài SEO/bố cục/danh mục con hoặc sản phẩm phù hợp có thể làm nó đủ điều kiện, đồng thời phải qua robots/canonical/retired-term checks. Không ẩn menu chỉ vì danh mục chưa ở sitemap nếu chưa có yêu cầu sản phẩm.

Mốc production đã quan sát: **Hộp giấy cứng, term 88** từ 0 mẫu/noindex/ngoài XML sang 1 mẫu/index/canonical đúng/có trong XML. Đây là thay đổi dữ liệu qua CMS, không phải sửa giao diện hay script tạo sitemap. Không cố định số lượng danh mục trong tài liệu thiết kế; ghi inventory theo ngày.

## Quyền và biên tập

Administrator quản lý danh mục sản phẩm. Editor mặc định chưa có quyền cấu trúc product_cat theo đối chiếu local Order 73 nhưng có thể được giao biên tập bài SEO qua Công cụ. Kiểm tra quyền từng tài khoản khi nghiệm thu; việc vào `/wp-admin` không chứng minh có Administrator. Không thêm hướng dẫn kỹ thuật về DB/role/sitemap vào giao diện dành cho khách chỉ để giải thích triển khai.

## Bằng chứng thiết kế sau migration

Order 72: sáu kiểu trang ở 390/1920 px qua bản HTML lấy từ hosting không thấy tràn ngang. Order 73: menu mobile 390×844 và mở bố cục Giấy kraft trong UX Builder đã được kiểm tra. Chưa có chu kỳ sửa/lưu Builder đầy đủ trên production; không gọi đây là nghiệm thu tất cả breakpoint, form đầu cuối hoặc Safari.

Sau thay đổi UI tiếp theo, kiểm tra ít nhất các viewport liên quan và hai phía breakpoint bị tác động; đối chiếu dữ liệu trống/có nội dung, nhãn dài, ảnh thiếu, focus/touch và đích CTA theo phạm vi. Xuất demo có chọn lọc từ nguồn được xác nhận, giữ tracking/credentials và DB ngoài demo. Ghi môi trường và giới hạn vào biên bản để mốc thiết kế không bị nhầm với tình trạng production hiện tại.
