# Slide 07 – Kiến trúc phần mềm

Thời lượng gợi ý: khoảng 1 phút 30 giây.

## Cách đọc hình

Hội đồng đọc hình từ trên xuống: trên cùng là phía người dùng, ở giữa là backend, dưới cùng là nơi lưu dữ liệu, còn cột bên phải là các dịch vụ bên ngoài.

## Client Tier

Trên cùng là hai ứng dụng phía người dùng.

Bên trái là ứng dụng web, viết bằng React, dùng Vite và TypeScript. Bên phải là ứng dụng di động, viết bằng React Native với Expo.

Cả hai đều gọi backend qua HTTPS, dữ liệu dạng JSON, và đi vào một cửa duy nhất là API Gateway.

## Application Tier

Phần giữa là backend, viết bằng Spring Boot 3.5 trên Java 21.

API Gateway kiểm tra token, rồi chuyển request vào 9 service nghiệp vụ. Mỗi service phụ trách một miền nghiệp vụ và có cơ sở dữ liệu riêng.

Khung nét đứt màu xanh ở giữa thể hiện bên trong một service. Mỗi service chia thành các lớp:

- lớp **api** nhận request,
- lớp **application** xử lý từng use case,
- lớp **domain** chứa nghiệp vụ,
- lớp **infrastructure** nối ra cơ sở dữ liệu và các dịch vụ bên ngoài.

Hộp Platform bên trái gồm Config Server và Eureka.

Hộp **Outbox relay** ở góc dưới thể hiện cách gửi sự kiện giữa các service. Sự kiện được ghi vào bảng outbox trong cùng giao dịch với dữ liệu, sau đó relay đẩy sang RabbitMQ. Nhờ vậy, sự kiện không bị mất khi một service gặp lỗi.

## Data Tier

Dưới cùng là phần lưu dữ liệu:

- **PostgreSQL 15**, mỗi service một cơ sở dữ liệu riêng.
- **Redis 7**, dùng để giới hạn tần suất gọi và giữ phiên real-time.
- **RabbitMQ 3.13**, là hàng đợi sự kiện giữa các service.

## External Services

Cột bên phải là 7 dịch vụ bên ngoài. Backend gọi 6 dịch vụ qua HTTPS.

Riêng YouTube thì khác: ứng dụng web phát video bằng trình phát nhúng (phần luyện nghe chép chính tả), backend chỉ lưu mã video. Vì vậy mũi tên tới YouTube đi thẳng từ ứng dụng web.

## Chuyển slide

Bảy dịch vụ bên ngoài này, cùng với các vai trò người dùng, em xin trình bày rõ hơn trong sơ đồ ngữ cảnh hệ thống ở slide tiếp theo.

## Nếu hội đồng hỏi

**Vì sao nhóm chọn microservice?**
Mỗi miền nghiệp vụ như học tập, chấm bài, mã kích hoạt, game, cộng đồng được tách riêng. Chấm bài bằng AI chạy nặng và lâu, nên nhóm tách ra để không kéo chậm các phần khác. Nếu một service bị lỗi, các phần còn lại vẫn chạy.
