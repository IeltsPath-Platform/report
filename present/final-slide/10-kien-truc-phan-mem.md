# Slide 10 – Kiến trúc phần mềm

Thời lượng gợi ý: khoảng 1 phút 30 giây.

## Cách đọc hình

Đọc từ trên xuống: trên cùng là phía người dùng, ở giữa là backend, dưới cùng là nơi lưu dữ liệu, cột bên phải là các dịch vụ bên ngoài.

## Client Tier

Hai ứng dụng phía người dùng: ứng dụng web viết bằng React 19 với Vite, và ứng dụng di động viết bằng React Native với Expo. Cả hai gọi backend qua HTTPS, dữ liệu dạng JSON, vào một cửa duy nhất là API Gateway.

## Application Tier

Backend viết bằng Spring Boot 3.5 trên Java 21.

API Gateway kiểm tra token, giới hạn tần suất gọi, rồi chuyển request vào 9 service nghiệp vụ bằng token nội bộ: User, Content, Learning, Assessment, Library, Access, Game, Community và Notification. Mỗi service lo một miền nghiệp vụ và có cơ sở dữ liệu riêng.

Hộp Platform gồm Config Server, nơi giữ cấu hình chung, và Eureka, nơi các service đăng ký để tìm thấy nhau.

## Data Tier

- **PostgreSQL 15:** mỗi service một cơ sở dữ liệu riêng.
- **Redis 7:** giới hạn tần suất gọi và bộ nhớ đệm.
- **RabbitMQ 3.13:** hàng đợi sự kiện giữa các service; sự kiện được gửi qua bảng outbox, em sẽ trình bày ở phần đồng bộ dữ liệu.

## External Services

Cột bên phải là 7 dịch vụ bên ngoài, cùng danh sách với sơ đồ ngữ cảnh. Backend gọi 6 dịch vụ qua HTTPS.

Riêng YouTube thì khác: ứng dụng web phát video bằng trình phát nhúng của YouTube, trong phần luyện nghe chép chính tả. Video đi thẳng từ YouTube tới trình duyệt, backend chỉ lưu mã video. Vì vậy mũi tên tới YouTube đi thẳng từ ứng dụng web, không qua backend.

## Chuyển slide

Tiếp theo em xin đi vào từng nhóm use case, bắt đầu với Khách, tức là người chưa đăng nhập.

## Nếu hội đồng hỏi

**Vì sao nhóm chọn microservice?**
Mỗi miền nghiệp vụ như học tập, chấm bài, mã kích hoạt, game, cộng đồng được tách riêng. Chấm bài bằng AI chạy nặng và lâu, nên tách ra để không kéo chậm các phần khác. Một service lỗi thì các phần còn lại vẫn chạy.

**Bên trong mỗi service chia thế nào?**
Chia bốn lớp: api nhận request, application xử lý từng use case, domain chứa nghiệp vụ, infrastructure nối ra cơ sở dữ liệu và dịch vụ bên ngoài. Chi tiết nằm trong Report 4.

**Ứng dụng di động có phát video YouTube không?**
Không. Trình phát YouTube nhúng chỉ có ở ứng dụng web, trong phần luyện nghe chép chính tả. Trên ứng dụng di động, YouTube chỉ xuất hiện dưới dạng đường link video mà học viên đính kèm khi đăng bài cộng đồng.
