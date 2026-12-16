# Git và worktree demo

## Production boundary · 16/12/2026

Checkout hiện tại phát hành từ main. Nhánh local lịch sử order-63 được giữ, không tạo worktree mới trong đợt tài liệu. [Phân biệt demo và hosting](production-boundary.md) · [Hồ sơ production đầy đủ](https://github.com/tahieu98/sobi-packaging/tree/main/go-live-process-details).

Đồng bộ dữ liệu production về demo chỉ thực hiện bằng bản xuất công khai có phạm vi được duyệt; không lấy SQL, credentials, GA4, private files hoặc cấu hình server. Main của hai repo có luồng phát hành riêng.
