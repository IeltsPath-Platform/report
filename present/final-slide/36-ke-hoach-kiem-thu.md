# Slide 36 – Kế hoạch kiểm thử

Thời lượng gợi ý: khoảng 1 phút 30 giây.

## Các mức kiểm thử

Nhóm em kiểm thử theo bốn mức, cộng thêm một bước nghiệm thu, tổng cộng hơn 3.800 ca kiểm thử, ghi trong bốn file Report 5.1 đến 5.4.

- **Unit test:** 2.938 ca cho 14 module backend, viết bằng JUnit 5 và Mockito, chạy tự động mỗi lần build.
- **Integration test:** 388 ca cho 18 tính năng, trong đó 50 ca bảo mật. Nhóm dùng Testcontainers để chạy trên PostgreSQL thật, không giả lập database.
- **System test:** 490 ca theo 21 luồng nghiệp vụ, chạy trên ứng dụng web bằng trình duyệt Chromium, với toàn bộ hệ thống dựng bằng Docker Compose.
- **Phi chức năng:** 38 ca về bảo mật và hiệu năng. k6 đo tải, Lighthouse đo tốc độ mở trang, Postman gửi các request kiểm tra bảo mật.
- **Nghiệm thu:** nhóm chạy các luồng người dùng cùng trung tâm IELTS Space.

## Lịch kiểm thử

Tuần 5 lập kế hoạch kiểm thử. Unit test và integration test chạy theo 3 vòng lặp, từ tuần 6 đến tuần 11. Tuần 11 đến 12 là system test và báo cáo. Tuần 13 là nghiệm thu và hỗ trợ.

## Tiêu chí nghiệm thu

Sản phẩm được nghiệm thu khi đạt đủ ba điều kiện: 100% ca Must-Pass đạt, tỉ lệ đạt từ 95% trở lên, và không còn lỗi mức Critical hoặc High chưa xử lý.

## Môi trường và dữ liệu

Toàn hệ thống chạy bằng Docker Compose. Dữ liệu kiểm thử do nhóm tự tạo, không dùng dữ liệu học viên thật; có tài khoản demo cho từng vai trò.

## Chuyển slide

Đó là toàn bộ phần trình bày của nhóm em.

## Nếu hội đồng hỏi

**Tỉ lệ đạt trong Report 5 chưa tới 95%?**
95% là tiêu chí nghiệm thu, không phải kết quả vòng đầu. Vòng đầu dùng để tìm lỗi. Mỗi lỗi được ghi lại kèm bước tái hiện, mức độ và người phụ trách; sửa xong thì chạy lại ở vòng sau, rồi mới nghiệm thu theo tiêu chí này. Chi tiết nằm trong Report 5.

**System test dùng công cụ gì?**
Theo Report 5.0, system test kết hợp hai cách: kiểm tra thủ công trên ứng dụng web, và thao tác tự động trên trình duyệt bằng Playwright điều khiển Chromium chạy ẩn. Các ca kiểm thử và kết quả ghi trong Report 5.3. System test chỉ chạy trên web; ca chỉ áp dụng cho màn hình di động được ghi là không áp dụng.

**Unit test và integration test khác nhau thế nào?**
Unit test kiểm tra từng lớp riêng lẻ, các phần phụ thuộc được giả lập bằng Mockito. Integration test chạy nhiều lớp cùng nhau trên database PostgreSQL thật do Testcontainers dựng, để bắt lỗi ở chỗ nối giữa các phần.
