# Order 93 — Chọn quy cách và xem ảnh sản phẩm

> [Order 2 · Thông số và báo giá](15-order-2-products.md) cập nhật cách hiển thị CSH, thứ tự kích thước và đơn giá.

Cập nhật 28/12/2026 cho WordPress Laragon và demo HTML. Quy tắc này thay phần nút màu so le trong Order 87. Website đang vận hành có quy trình triển khai riêng.

## Trạng thái của nút trong bảng thông số

| Tình huống | Hiển thị và hành vi |
| --- | --- |
| Chỉ có một giá trị | Hiển thị văn bản, giữ nguyên chữ thường trong g/m². Không tạo nút chọn giả. |
| Có nhiều giá trị | Nút nền trong suốt, chữ #2d1947, viền 1 px #bcb3c8. Bo góc 7 px, cách 8 px, đệm 8 × 13 px. |
| Di chuột, nhấn giữ hoặc focus bằng phím | Nền #f26921, chữ #2d1947, chuyển màu 160 ms. Khi nhả tay, hủy chạm hoặc rời nút, bỏ trạng thái chạm. |
| Cấu hình ban đầu và các trường tự chọn | Mỗi nút đang chọn có nền #f26921, chữ #2d1947 ngay từ lần vẽ đầu tiên. Giá trị hiện hành có viền ngoài tím 2 px cách nút 2 px và aria-pressed=true. Focus bàn phím thêm vòng xanh #075596 với khoảng trắng. |
| Đã bấm chọn | Giữ nền #f26921 và chữ #2d1947 sau khi rời chuột, nhấc tay hoặc chuyển focus. Áp dụng cả khi xác nhận lại giá trị ban đầu. Đổi giá trị bằng chuột, chạm hoặc bàn phím sẽ bỏ nền cam của lựa chọn cũ trong cùng trường. |
| Không khớp hoặc hết hàng | Thuộc tính disabled, chữ #756c80, viền #d8d2de. Hai đường chéo đỏ #cc2135 tạo dấu X, cách mép 3 px. Nhãn đọc màn hình kèm nguyên nhân. Không đổi màu khi trỏ, không đổi lựa chọn khi bấm. |

Nút cao tối thiểu 38 px, tăng lên 44 px ở chiều rộng đến 540 px. Nhãn nằm trên các nút ở màn hình nhỏ. Cho phép xuống dòng, không cắt số đo. Trên desktop từ 850 px, khung ảnh bám theo cuộn trong vùng chi tiết khi sản phẩm dùng bảng mới.

### Order 93 — Mã công khai và màu lựa chọn

Quy tắc này thay Order 92. Dùng aria-pressed=true trên nút còn khả dụng để tô nền cam. Khi một trường tự đổi, chuyển nền cam sang giá trị mới. Nút chưa chọn trở lại trong suốt sau khi rời chuột. Đặt opacity của dl.sobi-spec-list trong khung chi tiết bằng 1 để loại ảnh hưởng từ quy tắc dl của Flatsome (0,8). Kiểm tra cả độ mờ của phần tử cha và màu nút.

[CSH khi mở trang](order-93/default.png) · [CSH Kraft với quai đỏ](order-93/kraft.png) · [Nhãn trên ảnh](order-93/gallery.png)

Bảng thông số, tiêu đề, dữ liệu công khai và phiếu tư vấn chỉ dùng mã mẫu công khai của sản phẩm. Bảy ảnh kích thước có nhãn dòng CSH trên lớp giao diện, gồm cả ảnh nhỏ và phóng to. Tệp ảnh nguồn vẫn có số in sẵn.

[Ảnh SM khi đã chọn cỡ thứ hai và rời chuột](order-92/sm.png)

## Quan hệ và thứ tự thao tác

- SM có một mã chung và hai cỡ. Chỉ kích thước là nút. Giá lấy theo cỡ. Không dùng chuỗi mã hiển thị để tra giá.
- CSH chọn chất liệu, kích thước, rồi ruy băng. Chọn CSH Ivory hoặc CSH Kraft tương đương với chọn chất liệu tương ứng. Đổi chất liệu giữ cỡ và màu nơ nếu còn hợp lệ. Chọn Kraft khi đang ở cỡ nhỏ nhất sẽ chuyển sang cỡ khả dụng và gạch chéo 11 × 6 × 11 cm. Chọn lại Ivory để mở khóa.
- Đổi màu bằng cách đổi chất liệu. Đổi quai và định lượng bằng cách đổi cỡ. Nút đang khớp có viền tím. Giá trị còn lại bị khóa. Dòng hiện hành và khung giá thông báo thay đổi. Bảng tư vấn lưu một lựa chọn mới nhất cho mỗi sản phẩm.
- Trong CMS, khai báo thứ tự tham chiếu rồi nhân bản hoặc cập nhật hàng loạt. Bảng cuộn ngang, cố định cột mã và hàng tiêu đề. Khi nhập sai hoặc trùng tổ hợp phải có thông báo và giữ bảng đã lưu.

## Khung ảnh

Khung vuông dùng object-fit contain, bo góc 22 px. Bỏ phần tử giả tạo vòng tròn 58 px phía trên trái. Giữ nút tròn trắng 44 × 44 px, cách phải và dưới 16 px. Hai mũi tên chéo tím hướng ra ngoài trong vùng 16 × 16 px. Demo dùng SVG độc lập. Giữ mở phóng to, phím Escape, chuyển ảnh và cuộn dải ảnh nhỏ.

## Bằng chứng cũ của Order 91

- [Khung ảnh và thông số ở 1440 px](order-91/gallery-1440.png)
- [Nút CSH ở 1440 px](order-91/csh-1440.png) và [390 px](order-91/csh-390.png). Đang chọn CSH05 và trỏ vào CSH06.
- [Tham chiếu và chỉnh hàng loạt trong CMS](order-91/cms.png)

Đã đối chiếu Laragon và bản tĩnh ở 320, 390, 768, 1024, 1440 px, gồm kiểm tra thao tác chạm trên Chromium. Khi thay CSS hoặc tập tin xuất, kiểm tra cả bài cũ không có ma trận, bài SM và bài CSH.
