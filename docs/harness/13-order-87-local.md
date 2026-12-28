# Order 87 · Chuẩn tương tác thử nghiệm · 24/12/2026

**[Order 91 — Chọn quy cách và xem ảnh](14-order-91.md)** cập nhật ngày 28/12/2026. Dùng thứ tự tham chiếu theo sản phẩm, nền trong suốt, dấu X đỏ khi khóa và biểu tượng phóng to 16 px. Quy tắc này thay màu so le và yêu cầu mỗi dòng một mã trong bản thử cũ.

Phạm vi gồm Sobi Publisher Lab, website Laragon và demo tĩnh. Chờ duyệt thủ công trước khi phát hành. Không đồng bộ lên hosting.

## Thông số sản phẩm

Mỗi mã mẫu xác định một tổ hợp thông số. Dòng đầu là lựa chọn ban đầu. Ở một dòng có nhiều giá trị, các giá trị bằng nhau chỉ tạo một nút. Khi đổi một giá trị trùng ở nhiều mã thì giữ mã hiện tại nếu còn phù hợp, nếu không lấy mã đầu tiên phù hợp. Không ghép thuộc tính thành tổ hợp chưa khai báo. Ô trống kế thừa dữ liệu chung. Nếu không có giá trị nào thì ẩn dòng. Hàng thuộc tính chung là chữ thường trong bảng, không tạo nút. Không đổi bộ lọc của danh mục.

Trong .sobi-spec-list chỉ đếm các hàng có nhiều lựa chọn. Hàng lẻ dùng nền #2d1947 và chữ trắng, hover hoặc focus-visible đổi sang nền #f26921 với chữ #2d1947. Hàng chẵn đảo lại. Nút bo 7 px, cách 8 px, cao tối thiểu 38 px trên desktop và 44 px khi màn hình không quá 540 px. Viền ngoài 2 px dành cho lựa chọn hiện hành, focus bàn phím có vòng xanh. Dùng button, aria-pressed và thông báo mã đang chọn qua aria-live. Cho phép xuống dòng. Trên điện thoại đưa nhãn lên trên các lựa chọn.

Giữ bố cục ảnh và nội dung đang dùng. Ảnh đại diện là ảnh đầu trên trang chi tiết và ảnh ở danh mục. Dải thu nhỏ gồm đại diện và album theo thứ tự, không trùng ảnh. Đổi ảnh độc lập với mã mẫu. Khi chọn tư vấn, chuyển mã đang chọn sang danh sách báo giá. Vẫn giữ quy tắc một dòng cho một sản phẩm.

## Biên tập sản phẩm

Tách phần nội dung và cột duyệt bài. Cột chính có tiêu đề, mô tả, nội dung, ảnh, mã mẫu và SEO. Cột bên giữ nút lưu, kiểm tra, duyệt và danh mục. Thu về một cột khi chiều rộng không quá 1120 px. Tách việc nhập Media khỏi việc đăng. Hiện rõ số lượng ảnh, lựa chọn đại diện duy nhất, chức năng bỏ ảnh và đổi thứ tự trước khi gắn. Không buộc người dùng nhập ID. Gỡ ảnh khỏi album giữ nguyên Media.

Kho tri thức trình bày khu tìm kiếm, biểu mẫu nhãn và cây chủ đề. Hiển thị mã và đường dẫn, cho phép kiểm tra nguồn trước khi lưu. Không tự ghi đề xuất AI lên GitHub.

## Kiểm tra

Đã đối chiếu màu thực tế và đổi mã bằng chuột, bàn phím trên Chrome ở 1440 px và 390 px. Cả hai không phát sinh cuộn ngang. Đã thử bảy ảnh ở Laragon và ba ảnh có sẵn trong demo. Bản tĩnh không mô phỏng lưu dữ liệu CMS, Git hay tài khoản.
