# Order 2 · Cột thông số, kích thước và đơn giá

> [Order 4 · Ảnh theo lựa chọn và nhãn kích thước](harness/16-order-4-gallery.md) cập nhật cách gán ảnh cho từng dòng và khoảng cách nhãn trên điện thoại, máy tính bảng và PC.

Phạm vi gồm WordPress trên Laragon và bản HTML dùng để xem thử. [Quy chuẩn hình ảnh và nghiệm thu](harness/15-order-2-products.md). Dữ liệu CMS không nằm trong kho Git. Bản tĩnh mô phỏng báo giá và không gửi thông tin khách.

## Quản trị sản phẩm

Trong **Sản phẩm → Sửa sản phẩm → Sobi · Mã mẫu và thông số riêng**, chọn chế độ dưới tên từng cột rồi bấm **Cập nhật**. Có thể áp dụng cho cả cột chuẩn và cột thêm.

| Chế độ | Hiển thị cho khách |
| --- | --- |
| Nút chọn / Tự động | Hiển thị một giá trị bằng chữ. Khi có nhiều giá trị, dùng nút và kiểm tra quan hệ giữa các cột. |
| Văn bản | Cập nhật nội dung theo tổ hợp còn hàng đang chọn. Khi còn nhiều giá trị phù hợp, liệt kê chúng cách nhau bằng dấu /. |
| Ẩn hiển thị | Bỏ trường khỏi bảng công khai và dữ liệu chọn mẫu. Giữ dữ liệu trong CMS. |

Gỡ cột thêm sẽ xóa dữ liệu của cột. Nếu có thể cần lại, hãy chọn Ẩn hiển thị. Mã nội bộ chỉ dùng trong CMS. Chế độ hiển thị áp dụng cho bảng thông số, nội dung biên tập và bộ lọc danh mục được quản lý riêng.

Duy trì các trường tham chiếu phân biệt các tổ hợp có giá khác nhau. Nếu bỏ điều khiển Chất liệu nhưng giữ Mã mẫu tương ứng một đối một ở chế độ nút, mã có thể thay thế Chất liệu. Khi không phân biệt được giá giữa các tổ hợp còn hàng, hệ thống hiện **Liên hệ**. Kích thước bị ẩn hoặc có nhiều giá trị cùng lúc sẽ không tự điền một cỡ bất kỳ.

Trong **Sản phẩm → Hiển thị danh mục**, chọn **Tắt hiển thị tag mã sản phẩm trên ảnh thu nhỏ** rồi lưu. Bỏ chọn để bật lại. Cài đặt chung áp dụng cho các thẻ sản phẩm dùng chung mẫu. Việc tìm kiếm theo mã vẫn hoạt động.

## Đơn giá và thông báo

Mở **Đơn giá theo số lượng và chú thích giá**. Bấm **+ Thêm mốc giá** ở bảng chung hoặc tại từng dòng. Điền số lượng nguyên duy nhất từ 1 đến 10.000.000 và đơn giá VND gồm 1–12 chữ số, không nhập dấu phân tách. Có thể thêm và gỡ nhiều mốc. Dữ liệu toàn bảng tối đa 128 KiB, 60 tổ hợp và 8 cột thêm.

- Bảng riêng của tổ hợp thay toàn bộ bảng chung. Áp dụng mốc lớn nhất không vượt số lượng khách nhập. Dưới mốc đầu dùng Giá của dòng, kế đến giá WooCommerce hoặc Liên hệ. Mốc 1 thay giá cơ sở.
- Ví dụ kiểm thử với mốc 1, 1.000, 10.000 và đơn giá tương ứng 100.000, 86.000, 68.000 đồng. Khi đặt 9.999 cái, đơn giá là 86.000 đồng. Không lưu các giá thử vào danh mục.
- Tích **Hiện chú thích dưới giá sản phẩm**, nhập số lượng và lời nhắn tối đa 500 ký tự. Dùng `{qty}` để đưa số lượng vào câu. Để trống lời nhắn để dùng câu mặc định. Hệ thống thêm nhãn đỏ **Chú ý**. Số lượng của thông báo độc lập với bảng giá.
- Chú thích đã bật cho CSH và SM trên Laragon và bản demo. Vì cả hai đang hiển thị **Liên hệ**, lời nhắn mời khách liên hệ trực tiếp khi đặt số lượng lớn. Khi công bố giá bán lẻ, dùng lại `{qty}` trong lời nhắn để hiển thị mốc số lượng.
- Giá là thông tin tham khảo trên trình duyệt. Khi khách đổi kích thước, form chuyển về tư vấn giá riêng. Báo giá không thay giá thanh toán WooCommerce, không trừ kho và không tin giá từ trình duyệt làm đơn giá chốt.

## Chuẩn kích thước

Dùng **Cao × Ngang × Hông** kèm đơn vị. Điền thẳng giá trị đã chuẩn hóa trong CMS. Không đảo lần thứ hai trong giao diện, email hoặc Sheets.

| Mã nội bộ CSH | Cũ, Ngang × Hông × Cao (cm) | Mới, Cao × Ngang × Hông (cm) |
| --- | --- | --- |
| 00, chỉ Ivory | 11 × 6 × 11 | 11 × 11 × 6 |
| 01 | 14,5 × 6 × 11 | 11 × 14,5 × 6 |
| 02 | 18,5 × 9 × 12 | 12 × 18,5 × 9 |
| 03 | 19 × 9 × 17 | 17 × 19 × 9 |
| 04 | 19 × 9 × 21,5 | 21,5 × 19 × 9 |
| 05 | 26 × 12 × 20 | 20 × 26 × 12 |
| 06 | 28 × 9,2 × 21 | 21 × 28 × 9,2 |

Đã rà soát 35 sản phẩm local. CSH có 26 tổ hợp. Hai cỡ SM đã đúng thứ tự. 24 sản phẩm đơn đổi thứ tự kích thước. Trong đó SGD01, SGD01-T, CSH01 và O40-04 đến O40-18 dùng dữ liệu gốc Ngang × Cao × Hông. Với sáu mẫu demo O40-19 đến O40-24, tạm hiểu chiều cuối là chiều cao theo kiểu hộp. Cần đối chiếu bản vẽ trước khi báo giá thật. Chín sản phẩm không có bộ ba chiều được giữ nguyên.

Từ trang chi tiết, chọn **Nhận tư vấn mẫu này**. Kích thước đi vào giá trị ô sửa được của từng mẫu trên trang liên hệ và trang chủ. Khách sửa cỡ riêng ngay tại đây. Danh sách trình duyệt lưu theo sản phẩm. Với mẫu cũ lưu trước khi nâng cấp, chọn lại từ trang chi tiết để cập nhật. Lịch sử yêu cầu đã gửi giữ cách đọc cũ.

## Mã nguồn và kiểm tra

- Sobi Core 1.8.0 lưu `display`, `tiers`, `notice` trong `_sobi_matrix_v2` hoặc phần `presentation` của `_sobi_model_details_v1`. Mỗi dòng có thể có `tiers`. Tùy chọn chung là `sobi_hide_card_code`. Không tạo bảng SQL mới.
- Core xử lý lưu, xác thực, danh mục và nhận yêu cầu. Theme sobi-flatsome dựng bảng, ghép tổ hợp, hiển thị giá và chuyển dữ liệu vào form. Triển khai cùng nhau. Gói tương thích Order 90 chỉ bao gồm phần bảng mẫu.
- `infra/order-2/dimensions-local.php` là bản ghi chuyển đổi một lần cho dữ liệu Laragon xác định theo SKU và ID. Đã chạy và có cờ `sobi_height_first_v1`. Không chạy lại các trình nhập cũ lên bộ dữ liệu đã đổi. Sao lưu trước đổi nằm ngoài webroot và Git. Nếu cần phục hồi, đối chiếu dữ liệu hiện tại trước khi khôi phục từng trường, bài, tiêu đề ảnh và tùy chọn từ bản sao rồi làm mới bộ lọc.
- Chạy `infra/tests/model-table.php` và `infra/tests/order-91-facets.php` với đường dẫn wp-load.php trên bản local. Dùng `infra/tests/order-91.py` để kiểm tra giao diện. Kết xuất `rates.html` bằng `infra/tests/order-2-pricing.php` với wp-load.php và đường dẫn file, rồi chạy `infra/tests/order-2-pricing.py` với thư mục chứa file. Giá thử chỉ tồn tại trong phiên kiểm thử.
- Trong kho demo, chạy `python tools/export_demo.py --sync-order-2` với Laragon đã cập nhật rồi kiểm tra bằng `tools/verify_static.py`. Xem lại thay đổi HTML và tài nguyên trước khi phát hành. Bản demo cần xuất lại khi quản trị viên thay đổi dữ liệu local.
