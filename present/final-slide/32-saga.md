# Slide 32 – Nghiệp vụ đi qua nhiều service: Saga

Thời lượng gợi ý: khoảng 1 phút 30 giây.

## Vấn đề

Slide trước giải quyết việc gửi một sự kiện. Nhưng có những nghiệp vụ cần nhiều service cùng làm, lần lượt từng bước.

Vì mỗi service có database riêng, nếu một bước phía sau bị lỗi thì các bước phía trước đã ghi xong rồi. Hệ thống không có cách rollback chung để quay lại tất cả các bước một lúc.

Ví dụ: học viên gửi bài cho giám khảo chấm. Hệ thống đã trừ một lượt chấm của học viên ở service quản lý quyền lợi, nhưng đến bước tạo yêu cầu chấm ở service khác thì bị từ chối. Lúc đó lượt đã trừ phải được trả lại thế nào, khi không có transaction chung để rollback?

## Giải pháp đang dùng: Saga

Nhóm dùng mô hình saga. Nghiệp vụ được chia thành các bước nhỏ. Mỗi bước có transaction riêng trong service của nó, và các bước nối với nhau bằng sự kiện (gửi theo cách outbox ở slide trước) hoặc bằng lời gọi API giữa các service. Khi một bước lỗi, hệ thống chạy một bước bù trừ để đưa dữ liệu về trạng thái hợp lý.

Trong hệ thống có 2 luồng như vậy.

**Chấm Speaking của bài kiểm tra đầu vào.** Service chấm bài gửi yêu cầu chấm Speaking. Service học tập nhận yêu cầu, chấm bằng Azure Speech và mô hình ngôn ngữ, rồi gửi lại kết quả: một band, hoặc báo là chấm thất bại. Nếu thất bại hoặc không chấm kịp, phần Speaking không có điểm, còn các phần đã chấm vẫn giữ band. Học viên vẫn có kết quả đầu vào.

**Gửi bài cho giám khảo.** Service học tập trừ một lượt chấm giám khảo ở service quản lý quyền lợi, rồi gọi service chấm bài để tạo yêu cầu chấm. Nếu service chấm bài từ chối, ví dụ giám khảo đã chọn không nhận thêm bài, thì service học tập gọi lại service quản lý quyền lợi để hoàn đúng lượt đã trừ. Đây là bước bù trừ: hoàn tác một thay đổi đã ghi ở service khác. Em sẽ trình bày kỹ luồng này ở slide tiếp theo.

## Đánh đổi

Saga không có rollback tự động như một transaction thông thường. Mỗi bước bù trừ nhóm phải tự viết và tự kiểm thử. Ngoài ra, trạng thái của một nghiệp vụ nằm rải ở nhiều service, nên khi có sự cố sẽ khó lần theo hơn so với một hệ thống chỉ có một database.

## Nếu hội đồng hỏi

**Vì sao không dùng transaction phân tán hai pha (2PC)?**
RabbitMQ không tham gia được vào giao thức hai pha. Ngoài ra, 2PC phải khoá dữ liệu ở nhiều database cùng lúc cho đến khi tất cả đồng ý, nên một service chậm sẽ kéo chậm cả các service khác.

**Vì sao không dùng một framework saga như Axon hay Temporal?**
Các luồng của hệ thống ngắn, chỉ vài bước. Làm bằng sự kiện và lưu trạng thái trong database là đủ. Thêm một framework là thêm một hạ tầng nữa phải cài đặt và vận hành.

**Saga ở đây là choreography hay orchestration?**
Cả hai. Chấm Speaking đầu vào là choreography: các service phản ứng với sự kiện của nhau, không có nơi điều phối chung. Gửi bài cho giám khảo là orchestration: service học tập điều phối từng bước và quyết định khi nào chạy bước bù trừ.
