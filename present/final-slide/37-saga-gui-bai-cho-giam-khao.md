# Slide 37 – Saga có bù trừ: gửi bài cho giám khảo

Thời lượng gợi ý: khoảng 1 phút 30 giây.

## Cách đọc hình

Hình có bốn làn: học viên trên web, Learning service là nơi điều phối, Access service quản lý lượt chấm, và Assessment service nơi có giám khảo. Bên trái là luồng bình thường, bên phải, màu đỏ, là nhánh bù trừ.

## Luồng bình thường

Học viên gửi một bài viết cho giám khảo chấm.

Bước 1, Learning gọi Access trừ một lượt chấm giám khảo. Access ghi lần trừ này theo mã bài nộp, nên dù gọi lại nhiều lần cũng chỉ trừ một lượt. Thay đổi này đã được lưu xong trong database của Access.

Bước 2, Learning gọi Assessment tạo yêu cầu chấm và giao cho giám khảo mà học viên đã chọn.

Bước 3, khi giám khảo chấm xong, Assessment phát sự kiện qua RabbitMQ. Learning nhận kết quả, cập nhật bài, và học viên xem được điểm của giám khảo.

## Nhánh bù trừ

Vấn đề nằm ở bước 2. Lúc này lượt chấm đã bị trừ ở Access. Nếu Assessment từ chối, ví dụ giám khảo đã chọn không nhận thêm bài, thì lượt đã trừ đó là sai. Vì mỗi service có database riêng, hệ thống không thể rollback chung.

Nên Learning chạy bước bù trừ: gọi Access hoàn lại đúng lượt đã trừ. Access hoàn một lượt và chỉ hoàn một lần. Đây là rollback thật: hoàn tác một thay đổi đã ghi ở một service khác.

Nhóm em chỉ hoàn lượt khi Assessment trả lời rõ là không tạo yêu cầu. Nếu lỗi kiểu quá thời gian chờ hay mất kết nối, hệ thống không biết yêu cầu đã được tạo hay chưa. Lúc đó Learning không hoàn lượt mà gửi lại yêu cầu với cùng mã; Assessment chỉ tạo một lần. Nguyên tắc là: chỉ bù trừ khi chắc chắn bước sau không xảy ra.

## Bảng các trường hợp

- Assessment từ chối: Learning gọi Access hoàn lại đúng lượt đã trừ ở bước 1, học viên không mất lượt.
- Lệnh hoàn lượt bị lỗi: lượt vẫn gắn với bài nộp, không mất. Lần gửi sau dùng lại đúng lượt đó, không trừ thêm.
- Học viên huỷ yêu cầu: Assessment đóng việc chấm trước, rồi Access hoàn lượt. Nếu lỗi giữa chừng thì gửi lại, bước đã làm không lặp lại.

Ý chính ở dải cuối: trừ lượt và hoàn lượt đều theo mã bài nộp, nên gọi lại nhiều lần cũng chỉ trừ một lần và hoàn một lần.

## Chuyển slide

Đó là cách nhóm em giữ dữ liệu đúng khi một nghiệp vụ đi qua nhiều service. Tiếp theo em xin trình bày kế hoạch kiểm thử.

## Nếu hội đồng hỏi

**Vì sao lỗi mạng ở bước 2 thì không hoàn lượt?**
Vì có thể Assessment đã tạo yêu cầu, chỉ là câu trả lời bị mất trên đường về. Nếu hoàn lượt thì học viên vừa được hoàn lượt vừa có giám khảo chấm. Hệ thống gửi lại với cùng mã yêu cầu, Assessment thấy mã đã có thì trả về yêu cầu cũ.

**Còn luồng AI chấm bài có trừ điểm thì sao?**
Luồng đó được sắp thứ tự để không cần bù trừ giữa các service. AI chấm trước, kết quả lưu ở trạng thái chờ thanh toán, trừ điểm ở Access là bước cuối và có khoá riêng của bài. AI lỗi thì chỉ trả lại lượt chấm trong ngày ngay trong Learning. Trừ điểm lỗi thì thử lại bước trừ điểm, không gọi lại AI.

**Trừ điểm khác trừ lượt thế nào?**
Điểm là tiền ảo trong sổ điểm của Access: chấm AI một bài Writing tốn 3 điểm, Speaking tốn 5 điểm. Lượt chấm giám khảo là quyền lợi đi kèm gói học, cũng do Access quản lý. Còn lượt chấm AI trong ngày chỉ là giới hạn chống lạm dụng, nằm ở Learning.
