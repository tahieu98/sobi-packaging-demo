# Sobi Packaging — demo HTML/CSS/JavaScript

[Order 94 · Thử duyệt hồ sơ sản phẩm](docs/order-94/index.html) · [Quy chuẩn và ảnh Publisher](docs/harness/17-order-94.md). HTML, CSS và JS độc lập dùng dữ liệu mẫu, không gọi AI hay WordPress. Giữ nguyên cửa hàng.

[Order 2 · Cấu hình sản phẩm, kích thước và báo giá](docs/order-2-products.md) · Xuất lại từ Laragon bằng lệnh `python tools/export_demo.py --sync-order-2`.

**[Order 91 — Hộp CSH và túi SM](docs/order-91.md)**. Bảng chọn theo thuộc tính, khóa tổ hợp không hợp lệ và đồng bộ biểu tượng phóng to trên 35 bài sản phẩm. Bản tĩnh lấy từ Laragon.

**[Giá theo mẫu và thông số tùy chỉnh](docs/order-90/index.html)** · 25/12/2026. Chọn SM01 hoặc SM02 theo mã, kích thước hay định lượng. Giá minh họa tĩnh, không kết nối CMS. [Hướng dẫn WordPress](https://github.com/tahieu98/sobi-packaging/blob/main/docs/model-pricing.md).

**[Order 88 · Biên tập ảnh 2.8.0](docs/order-88/index.html)** · Nhánh order-88 kế thừa order-87-local. Ba tệp HTML, CSS, JS dùng ảnh mẫu trong assets/media. Thử đổi đại diện, gỡ ảnh, đọc lại bản nháp và xem các lần gửi chung một ID. Tải lại trang sẽ đặt lại dữ liệu. Không kết nối CMS.

**[Order 83 · Minh họa Nhập theo tuyến](docs/order-83/index.html)** · 23/12/2026. Ba tệp HTML, CSS và JS độc lập trong docs/order-83/ dùng dữ liệu giả, không đọc tệp, không lưu bản nháp thực và không gọi mạng. Không đổi trang cửa hàng. [Nguồn Desktop và nghiệm thu](https://github.com/tahieu98/sobi-packaging/blob/main/docs/order-83.md).

**[Order 82 · Publisher 1.1](https://github.com/tahieu98/sobi-packaging/blob/main/docs/order-82.md)** cập nhật xác thực ứng dụng Windows và Sobi Core trên hosting. Demo vẫn dùng bản xuất tĩnh. Không đặt biểu mẫu đăng nhập, mã PHP hoặc mật khẩu ứng dụng tại đây.

## Order 81 · Phạm vi bản HTML · 22/12/2026

[Sobi Publisher 1.0](https://github.com/tahieu98/sobi-packaging/tree/main/docs/local-wordpress-publisher) chạy trên máy quản trị và gửi dữ liệu đã duyệt đến WordPress. [Hồ sơ production](https://github.com/tahieu98/sobi-packaging/blob/main/go-live-process-details/09-sobi-publisher.md) ghi thay đổi trong Sobi Core. Repo này chỉ phục vụ HTML, CSS và JavaScript tĩnh. Không đưa API, khóa, bản nháp hay plugin PHP vào demo. Production đã xác minh kết nối Publisher bằng khóa ứng dụng riêng và năm truy vấn chỉ đọc. Bản demo vẫn không có kết nối CMS. [Bằng chứng kết nối](https://github.com/tahieu98/sobi-packaging/blob/main/go-live-process-details/09-sobi-publisher.md). Khi cần đồng bộ, xuất riêng các trang đã duyệt và kiểm tra URL, ảnh, bộ lọc, mục lục và hiển thị trên điện thoại.

Production đã xác minh kết nối Publisher bằng khóa ứng dụng riêng và năm truy vấn chỉ đọc. Bản demo vẫn không có kết nối CMS. [Bằng chứng kết nối và phạm vi kiểm tra](https://github.com/tahieu98/sobi-packaging/blob/main/go-live-process-details/09-sobi-publisher.md).

**Schema doanh nghiệp · 21/12/2026.** Website WordPress trên Mắt Bão đã cập nhật Sobi Core 1.5.0. [Quản trị thị trường và ngôn ngữ](https://github.com/tahieu98/sobi-packaging/blob/main/docs/schema-settings.md) là chức năng của WordPress. Bản demo tĩnh không có CMS hoặc kết nối cơ sở dữ liệu của website thật.

**Điều phối báo giá.** Lần kiểm tra trên WordPress ngày 18/12/2026 ghi nhận luồng tự động đang tắt. [Hướng dẫn cho quản trị viên](https://github.com/tahieu98/sobi-packaging/blob/main/docs/quote-operations.md). Repo này chỉ trình bày form công khai. Không thêm bot, khóa, webhook hoặc dữ liệu CMS vào bản HTML.

Bắt đầu từ [bản đồ cấu trúc demo](docs/project-map.md) để tìm tuyến, mã giao diện, dữ liệu công khai và công cụ xuất.

## Website production và hồ sơ go-live

Repo này là **demo HTML/CSS/JS**, không phải WordPress đang chạy tại baobigiaysobi.vn. [Phân biệt môi trường](docs/production-boundary.md) · [Quy chuẩn sau go-live](docs/harness/09-production-go-live.md) · [Hồ sơ Mắt Bão/domain thật](https://github.com/tahieu98/sobi-packaging/tree/main/go-live-process-details) · [Order 76 production GA4/GTM](https://github.com/tahieu98/sobi-packaging/blob/main/docs/order-76.md).

Nội dung người dùng sửa trên hosting không tự xuất sang repo này. GitHub Pages không lưu DB WordPress hoặc đồng bộ sitemap của website thật. Order 76 chỉ cấu hình đo lường production qua GTM, không chép GA4, GTM, dataLayer hay dữ liệu báo giá vào demo. Đợt cập nhật này chỉ bổ sung tài liệu và không tái xuất HTML/CSS/JS.

Order 77 bổ sung điều phối, phân quyền và Telegram trong WordPress. Form tại demo HTML dùng để xem và thử tương tác trong trình duyệt. [Quy trình và kết quả thử trên Laragon](https://github.com/tahieu98/sobi-packaging/blob/main/docs/order-77.md)

## Order 71 · Lịch ảnh chiến dịch

Bản tĩnh tự đổi ảnh Giáng sinh tháng 12/2026 và Tết tháng 01/2027 theo giờ Việt Nam, sau đó dùng ảnh mặc định. Khi thay lịch trong CMS, chạy python tools/export_demo.py --sync-banner để lấy dữ liệu và ảnh mới. [Hướng dẫn](https://github.com/tahieu98/sobi-packaging/blob/main/docs/order-71.md)

## Order 70 · Nền hai bên trang chủ

Từ 1.200 px, các section giữa dải thông điệp và footer căn theo hàng báo giá. Chạy `python tools/export_demo.py --sync-banner` để cập nhật cả ảnh nền chiến dịch và bố cục từ WordPress. Bản này giữ giá đã xuất trước khi thử Google Sheets trên Laragon. [Hướng dẫn và kết quả kiểm tra](https://github.com/tahieu98/sobi-packaging/blob/main/docs/order-70.md)

[**Xem demo online**](https://tahieu98.github.io/sobi-packaging-demo/) · [Repository](https://github.com/tahieu98/sobi-packaging-demo)

Bản mô phỏng giao diện công khai của Sobi Packaging, cập nhật giao diện danh mục và thẻ sản phẩm theo Order 33 và Order 35 ngày 24/11/2026, cùng nền thanh thông tin doanh nghiệp theo Order 37 ngày 25/11/2026. Order 38 (26/11/2026): trang Sản phẩm có thanh danh mục hai cấp theo menu Danh mục, header/topbar mobile mới, thẻ quy trình gradient cam và không còn banner demo. Mở `index.html` trực tiếp bằng Chrome hoặc dùng preview bên dưới. Không cần WordPress, PHP, MySQL, npm hay bước build để xem demo.

## Order 69 · Banner 16:9

Trang chủ đang dùng video. Sau khi đổi chiến dịch bằng UX Builder, chạy `python tools/export_demo.py --sync-banner` với Laragon đang bật để lấy video, ảnh tĩnh hoặc bộ ảnh mới và đồng bộ CSS/JS. Trình chiếu hỗ trợ vuốt ngang, phím mũi tên và các nút chuyển ảnh. [Hướng dẫn và hình minh họa](https://github.com/tahieu98/sobi-packaging/blob/main/docs/order-69.md)

## Order 68 · Xem ảnh trong báo giá

Chọn **Báo giá** trên hai thẻ rồi bấm **Nhận báo giá** để xem ảnh, tên và SKU từng mẫu tại [Liên hệ](lien-he/index.html#yeu-cau-bao-gia). Bấm ảnh hoặc tên để xem lại chi tiết. Ảnh vuông từ 64 đến 96 px tùy chiều rộng form. Trang chủ và Liên hệ dùng chung danh sách khi chạy qua HTTP. [Ảnh kiểm chứng và quy cách](https://github.com/tahieu98/sobi-packaging/blob/main/docs/order-68.md)

## Order 67 · Giá tham khảo

Thẻ đặt **Khám phá** và **Báo giá** cùng hàng. Mẫu trống giá hiện **Liên hệ**. Giá VND phản ánh lần xuất từ WordPress gần nhất. Sau khi nhập giá hoặc đồng bộ Google Sheets trong WooCommerce, chạy `python tools/export_demo.py --sync-quotes` khi Laragon đang hoạt động để cập nhật thẻ và dữ liệu phân trang. [Hướng dẫn giá trong CMS](https://github.com/tahieu98/sobi-packaging/blob/main/docs/order-67.md)

## Chọn mẫu báo giá và chính sách

Ngày 15/12/2026 đã cập nhật 33 mẫu và 88 trang. Dùng HTTP hoặc GitHub Pages để danh sách được giữ khi chuyển trang. Trên [Sản phẩm](san-pham/index.html), chọn **Báo giá** ở từng mẫu rồi nhấn lại **✓ Báo giá** để mở danh sách. Nhập số lượng, kích thước cao × dày × ngang kèm đơn vị và ghi chú riêng. Dùng **Bỏ mẫu** để gỡ từng dòng hoặc **Thử yêu cầu khác** sau khi xem kết quả để xóa danh sách. Không nhập dữ liệu thật trên thiết bị dùng chung.

Bản demo giữ danh sách bằng localStorage và mô phỏng kết quả trên trình duyệt. Việc tiếp nhận, phân loại, lưu tệp, dọn Spam và đồng bộ Sheets thuộc WordPress. Footer có [Đặt hàng](chinh-sach-dat-hang/index.html), [Thanh toán](chinh-sach-thanh-toan/index.html), [Giao hàng và đổi trả](chinh-sach-giao-hang/index.html) cùng [Bảo mật](chinh-sach-bao-mat/index.html). Ba trang mới dùng nội dung minh họa.

Khi Laragon chạy ở `http://sobi-packaging.test/`, dùng Python và Beautiful Soup để chạy `python tools/export_demo.py --sync-quotes`. Nếu bộ sản phẩm đã đổi, đồng bộ danh mục trước.

## Mở bản demo

```sh
cd sobi-packaging-demo
python3 tools/serve.py
```

Mở http://localhost:4173/. Dừng bằng Ctrl+C trong cửa sổ Terminal đang chạy server. Nếu cổng đã có preview của phiên Codex này, mở URL trực tiếp; không cần chạy thêm server. Có thể chọn cổng khác bằng `python3 tools/serve.py --port 4174`.

Nhấp đúp `Start-Demo.command` để mở preview bằng Terminal trên macOS. Server thử nghiệm có hỗ trợ byte-range cho MP4. Cũng có thể mở `index.html` trực tiếp; clipboard và một số tính năng media có thể bị trình duyệt giới hạn ở địa chỉ file.

## Nội dung và tương tác

Order 40 xuất 17 danh mục WooCommerce và 33 mẫu sản phẩm, gồm 24 mẫu demo và chín mẫu có sẵn. Các danh mục và mẫu mới có thumbnail, mô tả và thông tin quy cách minh họa. Trang sản phẩm dùng `san-pham/{slug}/index.html`, danh mục con đi theo đường dẫn cha. Các đường dẫn cũ có trang chuyển hướng. [Manifest](docs/content-manifest.json).

Order 41 dùng nhóm thẻ có ảnh cho điều hướng cấp thứ hai ở trang cha, trang danh mục con và các trang phân trang. Dòng **Danh mục con của…** nằm ngay trên nhóm thẻ. [Bao bì khác](bao-bi-khac/index.html) · [Túi giấy kraft](tui-giay/tui-kraft/index.html).

- Header/mobile menu, menu danh mục WooCommerce, điều khiển bằng phím/Escape, link social và nút về đầu trang.
- Breadcrumb hiển thị trên một dòng và cuộn ngang khi thiếu chỗ. [Xem trang sản phẩm mẫu](san-pham/demo-bao-bi-gap-theo-kich-thuoc-bo-qua/index.html).
- Trang Sản phẩm có thanh danh mục cấp 1, tìm theo tên hoặc mã, phân trang 8 mẫu và trạng thái rỗng. Mở danh mục để xem các nhóm thẻ cấp tiếp theo.
- Danh mục cấp cha có cột lọc trên PC, bảng lọc trên tablet và mobile, lưới 4/3/2 cột, sắp xếp và chế độ danh sách. Bộ lọc dùng dữ liệu catalogue đã xuất và chạy trong trình duyệt.
- **Khám phá danh mục cùng nhóm** dùng thẻ có ảnh WooCommerce, dàn một hàng và cuộn ngang khi thiếu chỗ. [Hộp quà](hop-qua/index.html).
- Chi tiết mẫu: phóng ảnh, thông số, FAQ, chia sẻ/copy link, CTA điền sẵn tên mẫu.
- Giấy kraft: các anchor, bảng so sánh cuộn ngang trong khung và FAQ đóng/mở.
- Blog: 18 bài, lọc chuyên mục, tìm nội dung, phân trang 6 bài/trang, mục lục, bài liên quan và chia sẻ.
- Video MP4 homepage dùng file local; có controls, poster, autoplay tắt tiếng và fallback. Video mạng xã hội chỉ tải sau bấm, cần Internet và khả năng truy cập nền tảng tương ứng.
- Form báo giá: 12 loại bao bì, 34 tỉnh/thành, kích thước/số lượng, tổng hợp nhu cầu, prefill theo ứng dụng/sản phẩm, kiểm tra file (3 file, 8 MiB/file, 20 MiB tổng), consent và kết quả thử.
- Bình luận thử xuất hiện ngay trong phiên xem trên các bài Blog; không đăng lên website thật.

Form báo giá chỉ dựng bản tóm tắt trên thiết bị, không gửi email/lead/file đến Sobi, không lưu database và không giữ dữ liệu sau khi tải lại. Bình luận thử cũng không được đăng hoặc lưu lâu dài. Không mô phỏng khu vực wp-admin/UX Builder: đây là demo frontend công khai.

## Cấu trúc

- `index.html`, các thư mục route: trang HTML có sẵn nội dung.
- `assets/css/base.css`: grid/nút/form/accordion độc lập, thay runtime của parent theme.
- `assets/theme/`: CSS/ảnh/font/icon do dự án Sobi đang dùng; font kèm giấy phép OFL.
- `assets/media/`: media công khai được trang tham chiếu, bao gồm MP4.
- `assets/js/sobi.js`: tương tác giao diện từ dự án, đã bỏ gửi báo giá đến server.
- `assets/js/demo.js`: bộ lọc/tìm/phân trang/form/bình luận mô phỏng.
- `assets/js/category-archive.js` lọc danh mục từ URL và dữ liệu xuất từ WooCommerce. Có thể kết hợp **Kiểu túi giấy** và **Ngành hàng**. [Xem ví dụ Kraft và nông sản](tui-giay/index.html?kieu=tui-kraft&nganh=nong-san-trai-cay-hat).
- `assets/js/data.js`: dữ liệu công khai của sản phẩm/bài viết/trang.
- `tools/serve.py` mở bản xem trước. `tools/export_demo.py --sync-catalogue --catalogue-routes routes.json` đồng bộ catalogue từ website WordPress đang chạy và cần beautifulsoup4. Tạo `routes.json` bằng chế độ `export` của migration Order 40 trong repo WordPress. Các chức năng nhập và biên tập chạy trong CMS WordPress.

Order 45 xuất các nhóm, nhãn và lựa chọn bộ lọc đã cấu hình cho từng danh mục trong WordPress. JavaScript lọc các mẫu bằng khóa lựa chọn xuất cùng trang. Sau khi lưu thay đổi trong CMS, chạy lại lệnh đồng bộ catalogue để các trang demo nhận cấu hình mới.
- `docs/github-pages-costs.md`: nghiên cứu chi phí và các phương án xuất bản.
- `docs/pages-workflow.yml.example`: workflow GitHub Pages mẫu, chưa được kích hoạt.

Đường dẫn tương đối hỗ trợ đặt toàn bộ demo tại root hoặc dưới `/sobi-packaging/` trên GitHub Pages. Mọi liên kết nội bộ trỏ đến tệp HTML, không gọi WordPress REST/admin-post. Không đưa thông tin đăng nhập, SQL, private quote files hoặc Flatsome parent vào thư mục này.

## Ghi nhận khi chuyển đổi

Trang Blog nguồn có phần danh sách trống tại thời điểm xuất lần đầu (hiện đã được sửa ở WordPress), trong khi ba chuyên mục vẫn trả đủ 18 bài. Demo dựng danh sách Blog bằng chính các thẻ bài viết công khai đó.

Lần xuất ban đầu thiếu thông tin liên hệ trong header/footer. Ngày 21/11/2026, cả 60 trang HTML đã nhận email, địa chỉ, hotline và liên kết mạng xã hội từ phần công khai của WordPress local.

Đợt rà soát ngày 21/11/2026 đồng bộ header, footer và liên hệ nhanh trên 60 trang. Trang chủ có nút báo giá nhanh, hiệu ứng ở phần chữ của thẻ mẫu túi và bốn bước quy trình. Cả hai form báo giá dùng gợi ý nhập từ website nguồn.

Order 24 cập nhật dải thông điệp, form viền cam, bố cục tablet, ba CTA tím và thanh liên hệ mobile ghim ở đáy trên toàn site. [Chi tiết thiết kế và kiểm chứng](docs/order-24.md)

Chạy `python tools/export_demo.py --sync-audit` để cập nhật các phần này từ các trang công khai tại `sobi-packaging.test`. Lệnh `python tools/export_demo.py --contacts-only` làm mới riêng thông tin liên hệ trong các thành phần dùng chung. Hai lệnh cần Python 3.10 trở lên và beautifulsoup4.

Order 32 đồng bộ 35 trang catalogue và sản phẩm, gồm danh mục Túi giấy kraft, phụ kiện điện thoại, F&B và các mẫu SDD02, TCS02, SM01. Danh mục cấp cha lấy nhóm lọc từ dữ liệu công khai hiện có tại thời điểm xuất. Các lựa chọn giá phụ thuộc bảng giá WooCommerce.

Order 33 cập nhật viền khối giới thiệu, nút Zalo, tiêu đề và các nhóm trong bộ lọc. Thẻ danh mục con xếp ảnh bên trái ở mọi kích thước. Danh mục liên quan hiển thị ảnh có sẵn và đổi màu khi tương tác. Trang chủ, Sản phẩm, danh mục cha, danh mục thứ cấp và chi tiết dùng chung kiểu thẻ sản phẩm.

Order 35 đổi trạng thái tương tác của thẻ danh mục con sang nền cam và chữ tím. Trạng thái này áp dụng cho hover, focus và chạm. Dòng Xem danh mục được bỏ khỏi các thẻ danh mục con.

Order 36 bỏ chú thích dưới banner video Trang chủ. Trình phát dùng đường dẫn MP4 tương đối trong bản demo và phát được trên GitHub Pages, máy chủ thử nghiệm và khi mở trực tiếp `index.html`.

Order 47 đồng bộ bài SEO và UX Block trên các trang danh mục. Hai phần theo chiều rộng của khung danh sách sản phẩm. Ở [Túi Tết](tui-tet/index.html), nút giữ khoảng cách 10 px khi cùng hàng hoặc xuống dòng, còn các thẻ “Ba điểm cần cân nhắc” tự xếp theo chiều rộng có sẵn. Nội dung hiển thị lấy từ lần xuất WordPress.

Phần hoàn thiện Order 47 áp dụng thanh nhảy mục mobile đã duyệt, đồng bộ ô số trong `.sobi-pagination` và hiển thị icon Facebook cùng icon sao chép ở trang bài Blog và chi tiết mẫu. Facebook và clipboard dùng URL của bản demo đang xem.

Order 48 đồng bộ thanh thông tin bài, mục lục trong bài và nút mục lục ghim, các UX Block nút và tư vấn, cùng bài viết liên quan. Chạy `python tools/export_demo.py --sync-blog-editorial` để cập nhật các bài đã có trong demo từ WordPress local. [Xem bài mẫu](blog/quy-trinh-san-xuat-tui-giay-bang-may-tai-sobi/index.html)

Chạy `python tools/export_demo.py --sync-catalogue` để tái xuất từ WordPress local. Chế độ này đọc các trang, ảnh và mã giao diện công khai qua HTTP rồi lưu thành HTML, CSS và JavaScript.

Các trang Sample Page/Hello world cũ được giữ để tránh thiếu nội dung public, nhưng không đưa vào menu chính/danh sách Blog 18 bài. Nội dung/thông số mẫu vẫn là dữ liệu demo của dự án nguồn.

Đây là bản copy độc lập. Website XAMPP, database và gói bàn giao không bị sửa. Bản demo được quản lý trong repository public riêng `tahieu98/sobi-packaging-demo`. Repository WordPress `tahieu98/sobi-packaging` tiếp tục private; dữ liệu/backend của website thật không được đưa sang đây.

## Kết quả kiểm tra

Order 33 đã kiểm tra 67 trang và các liên kết tài nguyên dưới đường dẫn project. Chrome được dùng để kiểm tra bộ lọc, sắp xếp, chế độ danh sách, hộp thoại mobile và hiệu ứng thẻ bằng chuột, bàn phím và chạm ở các chiều rộng từ 320 đến 1440 px.

Order 32 đã kiểm tra các tuyến catalogue ở 8 độ rộng trên Chrome, từ 320 đến 1.440 px. Đã thử bộ lọc, sắp xếp, menu, FAQ, phóng ảnh và điền sẵn nội dung báo giá dưới đường dẫn project.

Xem [kết quả Order 24](docs/order-24.md#tái-xuất-và-kiểm-chứng) cho bố cục và tương tác trang chủ. Báo cáo ngày 17/11/2026 ghi lại 30 cặp đo desktop, tablet và mobile, gồm icon mũi tên, grid Liên hệ, bảng kraft, form và caption video. [Báo cáo so với WordPress](docs/layout-parity.md)

- Order 8: 60 tệp HTML trả HTTP 200; đã kiểm tra 5.274 tham chiếu local, không có đích bị thiếu. 17 trang danh mục mới được kiểm tra trên WordPress/demo ở 390/768/1440px; xem [chi tiết](docs/subcategory-pages.md).
- 12 trang đại diện × 390/768/1440 px: 36/36 lượt có một H1, không tràn ngang và không có ảnh hỏng được phát hiện.
- Đã thử menu/tab/Escape, menu mobile, tìm/lọc/phân trang/empty state, gallery, prefill sản phẩm, form báo giá/reset, chọn PNG/chặn TXT, FAQ, bình luận thử và copy link.
- Đã kiểm tra đường dẫn project `/sobi-packaging/` và 404 lồng nhiều cấp. MP4 có cùng SHA256 với nguồn; request byte-range trả HTTP 206 đúng độ dài.
- Báo cáo: `docs/static-verification.json`, `docs/browser-verification.json`; ảnh `docs/screenshots/home-desktop.jpg`.
- Chưa nghiệm thu trên Safari/thiết bị vật lý; video Facebook/YouTube bên ngoài phụ thuộc dịch vụ và kết nối. Quản trị WordPress/UX Builder, lưu database, email/CRM và xử lý file phía server thuộc website gốc, không nằm trong demo frontend.


## GitHub Pages

Repository này chỉ chứa demo. GitHub Pages phục vụ các tệp static từ nhánh `main`, thư mục gốc (`/`); không chạy WordPress/PHP hoặc công cụ Python. Đường dẫn public là https://tahieu98.github.io/sobi-packaging-demo/.

Khi cần cập nhật demo: sửa tệp, kiểm tra, commit và `git push origin main`. GitHub tự dựng lại Pages sau khi nhánh `main` được cập nhật. Đây là luồng riêng với repository WordPress và không triển khai vào XAMPP. Không cần npm, Git LFS, workflow custom hoặc dịch vụ video trả phí cho bản hiện tại.

## Order 49

Bản HTML có trang đội ngũ và hồ sơ nhân sự, tối đa ba thẻ bài liên quan, nút sao chép ở nhóm chia sẻ cuối bài và mục lục ghim có nút đóng. Bài SEO Túi giấy có nội dung mẫu với H3 và H4. [Đội ngũ](doi-ngu/index.html) · [Hồ sơ Sơn Nguyễn](doi-ngu/son-nguyen/index.html) · [Túi giấy](tui-giay/index.html#sobi-category-guide)

## Order 61 · Bảng nội dung và bài SEO

Trong WordPress, luồng biên tập chính là **Classic Editor/TinyMCE Visual và Code** cho bài SEO, Blog và nội dung bổ sung; Gutenberg/UX Builder chỉ là đường tương thích. Demo này chỉ là frontend HTML tĩnh công khai: không mô phỏng wp-admin, không lưu database và không thực hiện thao tác WordPress. `tools/export_demo.py --sync-category-editorial ROUTE` cập nhật bài SEO đã có, thêm bài SEO còn thiếu vào trang danh mục và bổ sung CSS/JS mục lục khi cần; đã kiểm tra focused không tái xuất toàn bộ. [Biên bản kiểm tra](docs/order-61-demo.json).

Khi WordPress nguồn chạy tại `sobi-packaging.test`, dùng `python tools/export_demo.py --sync-blog-editorial` để cập nhật các phần này từ HTML công khai. Trường chọn tác giả, thông tin nhân sự và cấu hình mục lục được biên tập trong WordPress.

## Order 62 · Nhãn Blog, CTA và mục lục

Nhãn chuyên mục và CTA nội dung dùng cặp màu tím/cam, viền 2 px và vùng bấm từ 44 px. Hover, focus và chạm áp dụng cùng biến thể màu trên thẻ Blog, bài liên quan, CTA trang chủ, thẻ sản phẩm, menu và các liên kết dùng chung. [Trang Blog](blog/index.html)

Mục lục đầu bài và mục lục ghim ở **Túi giấy kraft** giữ đúng số đã nhập trong chuỗi tiêu đề. Để cập nhật sau khi biên tập tùy chọn **Tự động đánh số theo cấp tiêu đề** trong WordPress, chạy `python tools/export_demo.py --sync-category-editorial tui-giay/tui-kraft/` từ thư mục demo. [Bài SEO Túi giấy kraft](tui-giay/tui-kraft/index.html#sobi-category-guide) · [Mã nguồn WordPress và kết quả kiểm tra](https://github.com/tahieu98/sobi-packaging/blob/main/docs/order-62.md)

## Order 63 · Số mục lục theo cấp cha

Mục lục đầu bài và mục lục ghim hiển thị cùng số phân cấp. Trong bài mẫu, hai câu hỏi dưới mục **6. Câu hỏi thường gặp** hiện **6.1.** và **6.2.**. Bản cập nhật đồng bộ 19 trang có bật đánh số và stylesheet mục lục trên 20 trang. Công cụ xuất bài lấy số phân cấp từ HTML WordPress khi xuất lại. [Bài mẫu](blog/quy-trinh-san-xuat-tui-giay-bang-may-tai-sobi/index.html#cau-hoi-thuong-gap) · [Kiến trúc và kiểm tra](https://github.com/tahieu98/sobi-packaging/blob/main/docs/order-63.md)

## Order 56

Tiểu sử trên trang hồ sơ dùng toàn bộ chiều rộng bên trong khung, với khoảng đệm co giãn theo màn hình. Breadcrumb hiển thị **Trang chủ / Đội ngũ / Sơn Nguyễn**. Mục **Đội ngũ** dẫn về danh sách nhân sự trong bản demo. [Hồ sơ Sơn Nguyễn](doi-ngu/son-nguyen/index.html)

Trang hồ sơ lấy CSS từ `assets/theme/sobi.css`. Công cụ `tools/export_demo.py` chuyển đường dẫn trong breadcrumb từ WordPress sang URL tương đối của bản HTML.

## Đồng bộ ảnh đại diện nhân sự

Sau khi lưu ảnh đại diện trong WordPress, mở Laragon và chạy `python tools/export_demo.py --sync-team` tại thư mục repo demo. Lệnh xuất lại trang Đội ngũ và các hồ sơ đang hiển thị, tải ảnh công khai cùng các kích thước trong `srcset` vào `assets/media/` và tạo URL tương đối. Mã phiên bản của từng ảnh thay đổi theo nội dung tệp, kể cả khi ảnh mới dùng cùng tên.

Đưa HTML, ảnh và `docs/content-manifest.json` đã cập nhật lên nhánh `main` để GitHub Pages triển khai. Chế độ `--sync-blog-editorial` cũng dùng cùng quy trình xuất nhân sự. [Đội ngũ](doi-ngu/index.html) · [Hồ sơ Sơn Nguyễn](doi-ngu/son-nguyen/index.html)

## Gallery chi tiết sản phẩm

Chọn ảnh thu nhỏ rồi bấm ảnh chính để mở ở đúng vị trí. Dùng nút mũi tên, phím mũi tên, vuốt hoặc cuộn ngang để chuyển ảnh. Bấm **×**, vùng nền tối hoặc phím Escape để đóng. Khung ảnh 1:1 giữ toàn bộ hình. [Mẫu có bốn ảnh](san-pham/demo-tui-kraft-day-rong-cho-do-mang-di/index.html)

Sau khi sửa thư viện ảnh trong WooCommerce, chạy `python tools/export_demo.py --sync-product-galleries` khi Laragon đang hoạt động. Lệnh cập nhật gallery và ảnh responsive trên các trang sản phẩm đã xuất, đồng thời đổi mã phiên bản khi nội dung ảnh, CSS hoặc JS thay đổi. Dùng lệnh xuất catalogue ở trên để thêm tuyến sản phẩm.

## Tab nội dung chi tiết sản phẩm

Khối dưới phần tóm tắt gồm **Mô tả sản phẩm**, **Thông tin mẫu** và **Ứng dụng và lưu ý khi lựa chọn**. Khi biên tập xong trong WooCommerce, chạy `python tools/export_demo.py --sync-product-content` để cập nhật các trang đã xuất. [Mẫu có ba tab](san-pham/demo-tui-kraft-day-rong-cho-do-mang-di/index.html#sobi-mo-ta-san-pham)

## Bảng Sobi trong bài SEO danh mục

Chèn và lưu bảng trong WordPress. Chạy `python tools/export_demo.py --sync-category-editorial giay-kraft/` với tuyến danh mục đã xuất trong demo và có bài SEO công khai ở WordPress. Nếu bản demo chưa có khối bài SEO, công cụ thêm khối vào đúng vị trí và bổ sung tài nguyên mục lục khi cần. Bản xuất dùng HTML đã dựng để hiển thị màu hàng đầu, màu cột đầu và khung cuộn ngang. [Xem thành phần bảng tại Giấy kraft](giay-kraft/index.html#so-sanh-kraft)

## Kiểm tra bản xuất ngày 15/12/2026 · Order 66

Thanh địa chỉ và email được phép xuống dòng trên màn hình hẹp. Đã kiểm tra trên Chromium ở 320–1440 px và đối chiếu bộ lọc Túi giấy kraft với WordPress tại 390, 1180, 1181 và 1440 px. [Báo cáo WordPress](https://github.com/tahieu98/sobi-packaging/blob/main/docs/order-66.md)

Cài thư viện bằng `python -m pip install -r tools/requirements-export.txt`, chạy `python tools/serve.py --port 4173` rồi mở cửa sổ thứ hai ở cùng thư mục. Thay đường dẫn MP4 nếu nguồn video ở nơi khác.

```powershell
python tools/verify_static.py --port 4173 --video-source 'G:/laragon/www/sobi-packaging/wp-content/uploads/2026/11/sobi-san-xuat-1080p.mp4'
```

[Kết quả kiểm tra tĩnh](docs/static-verification.json) phân biệt 88 trang nội dung và 78 trang chuyển hướng. Mỗi trang nội dung có một H1. Liên kết trên từng trang chuyển hướng phải dẫn trực tiếp tới trang nội dung. Kiểm tra này chỉ áp dụng cho bản tĩnh, không đánh giá bảo mật của WordPress.

[Mẫu tương tác Order 87](docs/order-87/index.html) · Mở trực tiếp trên nhánh order-87-local để thử đổi mã, kích thước và ảnh. Giữ riêng khỏi bộ xuất trang chính và GitHub Pages.

**Order 95 · Nguồn chuẩn và ranh giới phát hành.** [Báo cáo audit](docs/order-95-source-audit.md). Bản này chỉ giữ HTML/CSS/JS và dữ liệu công khai.

**Order 96.** [Option không tương thích theo tổ hợp](docs/order-96.md).
