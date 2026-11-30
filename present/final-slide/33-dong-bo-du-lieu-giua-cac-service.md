# Slide 33 – Đồng bộ dữ liệu giữa các service

Thời lượng gợi ý: khoảng 1 phút 30 giây.

## Mở đầu

Ở slide kiến trúc, nhóm em đã trình bày hệ thống gồm 9 service. Cách chia này có một điểm yếu mà nhóm phải xử lý ngay từ đầu, đó là đồng bộ dữ liệu giữa các service.

## Vấn đề

Mỗi service có database riêng, nên không có một transaction chung giữa các service.

Khi một thay đổi ở service này cần báo cho service khác, có ba tình huống có thể xảy ra:

1. Service đã ghi dữ liệu xong, nhưng gửi sự kiện đi thì bị lỗi. Service bên kia không bao giờ biết có thay đổi.
2. Một sự kiện bị gửi lại và bên nhận nhận được hai lần. Ví dụ, một lần cộng điểm có thể bị cộng hai lần.
3. Service bên nhận đang gặp sự cố đúng lúc sự kiện tới.

## Giải pháp đang dùng

Nhóm dùng ba cách, mỗi cách xử lý một tình huống ở trên.

**Thứ nhất, Transactional Outbox.** Khi ghi dữ liệu, service ghi luôn sự kiện vào một bảng riêng gọi là outbox, trong cùng một transaction. Như vậy dữ liệu và sự kiện cùng thành công hoặc cùng thất bại. Sau đó, một tiến trình chạy khoảng 2 giây một lần đọc bảng này và gửi sự kiện lên RabbitMQ. Sự kiện chỉ được đánh dấu là đã gửi khi RabbitMQ xác nhận đã nhận.

**Thứ hai, consumer idempotent.** Mỗi service bên nhận ghi lại những sự kiện đã xử lý, dựa vào mã sự kiện hoặc phiên bản của kết quả. Nếu nhận lại một sự kiện cũ thì bỏ qua. Riêng việc cộng và trừ điểm có một khoá duy nhất cho mỗi giao dịch, nên một giao dịch chỉ được ghi một lần.

**Thứ ba, retry và dead-letter queue.** Nếu bên nhận xử lý lỗi, sự kiện được đưa vào hàng đợi chờ và thử lại sau 30 giây. Nếu thử đến lần thứ 5 vẫn lỗi, hoặc sự kiện sai định dạng, thì sự kiện được chuyển sang một hàng chờ riêng để người vận hành kiểm tra.

## Ví dụ

Khi giám khảo chốt điểm một bài Writing, service chấm bài lưu kết quả và sự kiện trong cùng một lần ghi. Sự kiện đi qua RabbitMQ. Service học tập nhận để cập nhật tiến độ của học viên, còn service thông báo nhận để báo kết quả.

## Đánh đổi

Cách làm này có cái giá của nó. Dữ liệu ở service bên nhận không cập nhật ngay mà chậm vài giây. Đây là nhất quán sau một khoảng thời gian, gọi là eventual consistency. Ngoài ra, hệ thống có thêm bảng outbox và các hàng đợi mà nhóm phải theo dõi khi vận hành.

## Chuyển slide

Đây là cách để một sự kiện đi tới nơi một cách chắc chắn. Còn khi cả một nghiệp vụ cần nhiều service cùng tham gia, nhóm dùng thêm saga, em xin trình bày ở slide tiếp theo.

## Nếu hội đồng hỏi

**Chậm vài giây có ảnh hưởng gì tới người dùng không?**
Có, nhưng nhỏ. Ví dụ, sau khi giám khảo chốt điểm, tiến độ học tập của học viên có thể cập nhật sau vài giây. Những thao tác cần kết quả ngay, như đăng nhập hay nộp bài, chỉ chạy trong một service nên không bị ảnh hưởng.

**Nếu RabbitMQ bị sập thì sao?**
Sự kiện vẫn nằm trong bảng outbox, chưa bị đánh dấu là đã gửi. Khi RabbitMQ chạy lại, tiến trình gửi sẽ gửi tiếp. Mỗi sự kiện được thử gửi tối đa 20 lần.

**Sự kiện vào dead-letter queue rồi thì xử lý thế nào?**
Người vận hành xem nguyên nhân, sửa lỗi rồi cho sự kiện chạy lại. Hệ thống không tự bỏ sự kiện đó đi.
