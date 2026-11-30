# Slide 30 – Kiến trúc deployment

Thời lượng gợi ý: khoảng 1 phút 30 giây.

## Mở đầu

Slide này cho thấy hệ thống được triển khai ở đâu và các phần nối với nhau thế nào. Em xin đi từ trên xuống.

## Phía người dùng

Bản build web, viết bằng React và Vite, nằm trên dịch vụ host tĩnh Vercel. Trình duyệt tải bản build về rồi chạy trên máy người dùng.

App di động viết bằng React Native, build bằng Expo EAS, chạy trên Android và iOS.

Cả web và app đều gọi vào server qua HTTPS cổng 443, gồm REST và WebSocket cho phần game.

## Server

Toàn bộ backend chạy trên một máy Linux, dùng Docker Compose.

Caddy là cửa vào duy nhất từ Internet. Caddy lo HTTPS, chỉ mở cổng 80 và 443, rồi chuyển request vào api-gateway ở cổng 8080. Gateway chuyển tiếp tới 9 service nghiệp vụ. Bên cạnh đó, config-server cấp cấu hình, còn eureka-server giúp các service tìm thấy nhau.

## Dữ liệu

PostgreSQL chứa 9 database, mỗi service một database và một tài khoản riêng. RabbitMQ chuyển sự kiện giữa các service. Redis làm cache và giới hạn tần suất.

Dữ liệu nằm trên volume, nên không mất khi container khởi động lại. Bộ giám sát gồm Prometheus, Loki, Tempo và Grafana là tuỳ chọn, bật khi cần.

## An toàn khi chạy

Mọi container chạy bằng user không phải root, có giới hạn RAM, tự khởi động lại khi lỗi, và chỉ nhận đúng file biến môi trường của mình.

## Bên phải: build, deploy và backup

GitHub Actions chạy CI, build 12 image và đẩy lên GHCR, mỗi image được đặt tag theo commit. Khi release, workflow Deploy SSH vào server và kéo đúng image của commit đó.

Về backup: mỗi đêm lúc 02:15 UTC và trước mỗi lần release, hệ thống dump 9 database cùng các file môi trường, rồi copy qua SSH sang một máy backup riêng có ổ đĩa mã hoá. Máy backup giữ 7 bản theo ngày và 4 bản theo tuần.

Cuối cùng, server gọi 7 dịch vụ ngoài qua HTTPS.

## Chuyển slide

Như vừa thấy, hệ thống có 9 service, mỗi service một database riêng. Cách chia này đặt ra một bài toán là đồng bộ dữ liệu giữa các service. Em xin trình bày ở slide tiếp theo.

## Nếu hội đồng hỏi

**Vì sao chỉ dùng một server?**
Quy mô hiện tại là học viên của một trung tâm. Nhóm đã đo tải với 100 người dùng, kết quả nằm trong Report 5.4. Các service không giữ trạng thái, nên khi cần có thể chạy thêm bản sau Eureka.
