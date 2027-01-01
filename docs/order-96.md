# Order 96 · Hiển thị option không tương thích trong bảng cấu hình

Ngày 01/01/2027. Sửa trạng thái option ở trang sản phẩm khi một tổ hợp không tồn tại trong bảng cấu hình.

## Nguyên nhân

`model-specs.js` trước đây chỉ bật ma trận ràng buộc khi HTML có `data-axes`. Một số bảng model cũ vẫn có nhiều trường biến đổi nhưng không lưu danh sách `axes`. Với sản phẩm SM, các dòng dữ liệu vẫn phân biệt theo `size` và `color`, nhưng `data-axes` rỗng khiến mọi màu được coi là khả dụng ở mọi cỡ.

## Thay đổi

- Đọc danh sách axes đã khai báo như trước.
- Khi danh sách này rỗng, suy ra axes từ các nhóm option có nhiều lựa chọn.
- Áp dụng cùng phép giao các dòng ứng với lựa chọn trước đó.
- Option không có dòng hợp lệ sẽ `disabled`, nhận nhãn lý do và dùng dấu gạch chéo đỏ qua CSS hiện có.
- Không thay đổi dữ liệu CMS, giá, ảnh hoặc quy tắc chọn của các bảng đã khai báo axes.

## Kết quả mong đợi

Với sản phẩm SM:

- Cỡ `18,5 × 14 × 7,5 cm` cho phép Trắng, Đỏ, Xanh lá và Hồng.
- Cỡ `21 × 17,5 × 8,5 cm` chỉ cho phép Trắng. Đỏ, Xanh lá và Hồng bị làm mờ và gạch chéo.
- Cỡ `25 × 21 × 9 cm` có cùng trạng thái như cỡ SM02.

CSH tiếp tục dùng `data-axes` đã khai báo và giữ hành vi dấu gạch chéo hiện có.

## Phạm vi phát hành

Đã cập nhật mã local, checkout GitHub WordPress và asset JS của demo tĩnh. Snapshot go-live không bị ghi đè. Cần một lượt release riêng nếu muốn đưa thay đổi này lên hosting production.

## Kiểm thử

`infra/tests/order-96-options.mjs` mô phỏng sáu dòng SM và xác nhận trạng thái màu ở hai cỡ. CSS hiện có kiểm tra `button:disabled::after` để vẽ hai đường chéo đỏ.
