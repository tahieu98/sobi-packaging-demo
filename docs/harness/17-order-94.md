# 17 · Order 94 · Duyệt hồ sơ sản phẩm

31/12/2026 · Sobi Publisher 2.9.0 · Sobi Core 1.8.2 thử tại Laragon

## Bố cục

Trong Quy trình 5 bước, đặt thẻ Chuẩn hóa sản phẩm trước thanh bước. Dòng phụ đếm nguồn văn bản đã chọn và báo riêng khi dùng thêm WordPress. Mở hướng dẫn riêng ngay trong thẻ. Đặt nút Dùng mẫu hướng dẫn dưới ô nhập, hỏi trước khi thay nội dung có sẵn và chọn phần cần điền. Xếp bảy trường theo lưới co giãn, nhãn đậm, mô tả ngay dưới. Hướng dẫn là yêu cầu trình bày, không được dùng để bổ sung thông số.

![Hướng dẫn riêng và bảy trường](order-94/huong-dan.png)

Mỗi tổ hợp dùng details và summary điều khiển bằng bàn phím. Khi thu gọn vẫn đọc được nguồn, trạng thái và các thông số. Mở dòng cần xác minh, hiển thị bản nguồn trên nền tím nhạt trước các ô sửa. Cho phép xuống dòng ở giá trị dài. Mỗi ô có nhãn, cột lưới tối thiểu 230 px khi đủ chỗ, cách nhau 12 px. Ở khung hẹp, xếp một cột. Dùng nền trắng, viền #e6e0e8, bo 10 px và màu chính #2d1947. Giữ cam #f26921 ở điều hướng. Trạng thái có chữ kèm màu xanh, hổ phách hoặc xám. Cần hiển thị lỗi trước khi xác nhận và giữ nội dung để sửa.

![Đối chiếu một tổ hợp có nguồn](order-94/to-hop.png)

## Quan hệ với trang sản phẩm

- C00 là tên trong WordPress, C01… là tổ hợp chiếu từ các cột được phép hiển thị. P01… là đoạn trong văn bản được chọn. Mã nguồn chỉ dùng khi biên tập.
- Giữ nguyên từng cặp chất liệu và cỡ. Ví dụ CSH trên Laragon có 13 tổ hợp và 7 cỡ, không ghép Kraft với 11 × 11 × 6 cm. Tôn trọng cột đang ẩn trong CMS hiện tại, kể cả khi tài liệu cũ mô tả một nút ruy băng. Khi không xác định được một ảnh duy nhất, không chọn tùy ý.
- Tách nội dung bài khỏi dữ liệu điều khiển giá, album, SKU, bộ lọc, vị trí danh mục và báo giá. Không biến thông số thành shortcode UX Builder. Đổi bảng tại CMS, tải lại đúng ID, kiểm tra lại hồ sơ trước khi viết.

## Nghiệm thu

Ảnh chụp phần giao diện Publisher trong Chrome, hồ sơ tạm và dữ liệu công khai từ Laragon. Kiểm tra 320, 440, 960 và 1440 px. Đã mở dòng, lưu, xác nhận, quay lại bản biên tập và kiểm tra khóa bảng tổ hợp. Trên trang CSH local, chọn cỡ 17 × 19 × 9 cm, kiểm tra aria-pressed, đủ 7 nút cỡ, đúng nhãn phụ và không tràn ngang. Demo tĩnh cho thử xác nhận, loại dòng thiếu đơn vị và hủy trạng thái duyệt khi đổi yêu cầu. Chưa thử lại trình soạn UX Builder trong đợt này. Không thay giao diện cửa hàng hoặc dữ liệu hosting.
