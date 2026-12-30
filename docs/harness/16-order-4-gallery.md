# Order 4 · Ảnh theo lựa chọn và nhãn kích thước

Trong **Sản phẩm → Sửa sản phẩm → Sobi · Mã mẫu và thông số riêng**, cuộn ngang tới **Ảnh minh họa**. Thêm ảnh vào album sản phẩm, lưu sản phẩm để cập nhật danh sách, rồi chọn một trong các cách sau.

- **Tự động theo kích thước** dùng ảnh có văn bản thay thế chứa duy nhất một bộ ba kích thước khớp chính xác thứ tự và đơn vị trên dòng. Ví dụ “Hộp CSH kích thước 12 × 18,5 × 9 cm, quai nhựa đen”. Chấp nhận dấu × hoặc x và dấu phẩy hoặc chấm thập phân. Không tự quy đổi đơn vị.
- **Ảnh cụ thể** ưu tiên tệp trong album theo ID Media, kể cả khi thay đổi thứ tự ảnh. Có thể gán theo màu và chất liệu bằng cách chọn riêng từng dòng hoặc dùng **Cập nhật nhiều dòng theo cùng một thuộc tính → Kích thước → Giá trị cần khớp → Ảnh minh họa**. Kiểm tra ảnh nhỏ rồi bấm **Cập nhật** để lưu.
- **Ảnh bìa** dùng ảnh đầu album. Nếu nhiều ảnh cùng ghi một kích thước, hãy chọn thủ công. Khi các dòng cùng một lựa chọn công khai có ảnh khác nhau, không tự đoán. Với CSH, gán cùng ảnh cho cả hai dòng ruy băng khi trường này đang ẩn.

## Hành vi trên trang chi tiết

Giữ ảnh bìa khi mở trang. Chọn nút hợp lệ sẽ chuyển ảnh chính và đánh dấu đúng ảnh nhỏ. Chỉ cuộn thanh ảnh nhỏ theo chiều ngang khi cần. Không di chuyển vị trí đọc hoặc tiêu điểm bàn phím. Phóng to phải mở đúng ảnh hiện hành. Chọn ảnh nhỏ vẫn hoạt động độc lập. Nếu không có ảnh nào liên kết, người xem tự duyệt album như trước.

CSH dùng bảy ảnh kích thước theo thứ tự sau. Mỗi cỡ dùng chung ảnh minh họa kích thước cho các chất liệu hiện có. Ảnh có thể khác màu giấy đang chọn.

| Cao × Ngang × Hông (cm) | Ảnh trong album |
| --- | --- |
| 11 × 11 × 6 | 3 |
| 11 × 14,5 × 6 | 4 |
| 12 × 18,5 × 9 | 5 |
| 17 × 19 × 9 | 6 |
| 21,5 × 19 × 9 | 7 |
| 20 × 26 × 12 | 8 |
| 21 × 28 × 9,2 | 9 |

## Bố cục và nghiệm thu

Nhãn phụ **(Cao × Ngang × Hông)** dùng 13 px, độ đậm 500 và chiều cao dòng 1,5. Cột nhãn trên màn hình rộng 148 px, khoảng cách cột 18 px. Bảng hẹp xếp nhãn và tùy chọn trên hai hàng cách nhau 14 px. Dưới hoặc bằng 960 px không ghim cả khối ảnh lên trên bảng thông số. Kiểm tra viền chọn, chạm, bàn phím, ảnh bìa, ảnh nhỏ, phóng to và form báo giá. Kiểm tra riêng khung 320, 440, 960 và 1767 px.

Sobi Core 1.8.1 lưu trường tùy chọn image_id theo dòng. Giá trị 0 chỉ ảnh bìa. Khi không có trường này, dùng quy tắc tự động. Chỉ xuất số thứ tự ảnh cần hiển thị trên trang. Không cần chuyển đổi dữ liệu CSH, ghi lại bài hay nhập lại ảnh.
