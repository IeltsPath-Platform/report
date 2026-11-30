# Slide 34 – Kế hoạch kiểm thử

Thời lượng gợi ý: khoảng 1 phút 30 giây.

## Các mức kiểm thử

Nhóm em kiểm thử theo bốn mức, cộng thêm một bước nghiệm thu, tổng cộng hơn 3.800 ca kiểm thử.

- Unit test: 2.938 ca cho 14 module backend, viết bằng JUnit 5 và Mockito, chạy tự động mỗi lần build.
- Integration test: 388 ca cho 18 tính năng, trong đó có 50 ca bảo mật. Nhóm dùng Testcontainers để chạy trên PostgreSQL thật, không giả lập database.
- System test: 490 ca theo 21 luồng nghiệp vụ, chạy trên web bằng trình duyệt Chromium.
- Phi chức năng: 38 ca về bảo mật và hiệu năng. k6 dùng để đo tải, Lighthouse đo tốc độ mở trang, Postman gửi các request kiểm tra bảo mật.
- Tuần 13 là nghiệm thu: nhóm chạy các luồng người dùng cùng trung tâm IELTS Space.

## Lịch kiểm thử

Tuần 5 lập kế hoạch kiểm thử. Unit test chạy từ tuần 6 đến tuần 10, integration test từ tuần 7 đến tuần 11, mỗi loại qua 3 vòng lặp. Tuần 11 đến 12 là system test và báo cáo. Tuần 13 là nghiệm thu và hỗ trợ.

## Tiêu chí nghiệm thu

Ở tuần 13, sản phẩm được nghiệm thu khi đạt đủ ba điều kiện: 100% ca Must-Pass đạt, tỉ lệ đạt từ 95% trở lên, và không còn lỗi mức Critical hoặc High chưa xử lý.

## Môi trường và dữ liệu

Toàn hệ thống chạy bằng Docker Compose. Dữ liệu kiểm thử do nhóm tự tạo, không dùng dữ liệu học viên thật.

## Chuyển slide

Đó là toàn bộ phần trình bày của nhóm em.

## Nếu hội đồng hỏi

**Tỉ lệ đạt trong Report 5 chưa tới 95%?**
95% là tiêu chí nghiệm thu ở tuần 13, không phải kết quả vòng 1. Vòng 1 dùng để tìm lỗi. Mỗi lỗi được ghi lại kèm bước tái hiện, mức độ và người phụ trách; sửa xong thì chạy lại ở vòng sau, rồi mới nghiệm thu theo tiêu chí này. Chi tiết nằm trong Report 5.
