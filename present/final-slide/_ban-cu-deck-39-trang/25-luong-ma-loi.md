# Slide 25 – Luồng mã lỗi · Từ phương án sai đến bài ôn

Thời lượng gợi ý: khoảng 1 phút 30 giây.

## Mở đầu

Điểm của KP cho biết học viên yếu ở đâu, nhưng chưa cho biết sai theo kiểu nào. Mã lỗi giải quyết việc đó. Luồng có 6 bước, đọc từ trái sang phải, hàng trên rồi hàng dưới.

## Sáu bước

**Bước 1, gắn mã lỗi.** Khi soạn câu trắc nghiệm, tác giả gắn mã lỗi cho từng phương án sai, tức là chọn phương án này nghĩa là đang mắc lỗi gì. Câu điền từ thì hệ thống tự phân loại khi học viên làm sai: viết quá số từ, sai định dạng số, sai số ít số nhiều, hoặc sai chính tả trong khoảng hai ký tự.

**Bước 2, chấm và ghi nhật ký.** Câu sai trả về mã lỗi của phương án học viên đã chọn. Mỗi câu trả lời được ghi vào nhật ký, kèm mã lỗi và thời gian làm.

**Bước 3, bằng chứng bẫy.** Mỗi mã lỗi ứng với một KP con, nhóm em gọi là bẫy, nằm dưới một KP cha. Nếu học viên trả lời đúng, mọi bẫy của câu đó được ghi là đã tránh được. Nếu học viên chọn đúng phương án bẫy, chỉ bẫy đó bị ghi sai. Trọng số chỉ 0.3, vì một lần chọn sai chưa chắc đã phản ánh đúng lỗi.

**Bước 4, trạng thái của bẫy.** KP con dùng cùng công thức và bốn trạng thái ở hai slide trước. KP con yếu nhất, trong số các KP con đã đủ dữ liệu, là lỗi chính của KP cha.

**Bước 5, sinh bài ôn theo lỗi.** Khi một bẫy rơi vào Ưu tiên, hệ thống tạo bài ôn không bắt buộc cho KP cha. Bộ câu được lọc đúng theo mã lỗi đó: ít nhất 3 câu, trong đó ít nhất 2 câu là câu bẫy. Mỗi lần nộp bài tạo tối đa một bài ôn kiểu này.

**Bước 6, học viên thấy gì.** Sau mỗi câu sai, học viên thấy tên lỗi và cách sửa. Trong báo cáo và cây kiến thức, các KP con hiện dưới KP cha khi đã có bằng chứng.

## Writing và Speaking

Dải màu vàng phía dưới: với Speaking, lỗi do AI đánh dấu trong bài nói cũng ghi bằng chứng sai cho KP bẫy. Với Writing, chỉ lỗi do giám khảo đánh dấu mới ghi bằng chứng, và tạo bài ôn ngay, không chờ KP con xuống Ưu tiên.

## Nếu hội đồng hỏi

**Vì sao Writing do AI chấm không ghi bằng chứng bẫy?**
AI chấm có thể xảy ra sai sót, nên lỗi AI chỉ ra trong bài viết chưa chắc đúng; đó cũng là lý do mọi màn hình kết quả chấm đều có dòng nhắc, như em đã nói ở slide 06. Ngoài ra một bài viết có rất nhiều lỗi nhỏ. Nếu ghi hết thì điểm KP bị kéo xuống vì những lỗi chưa được xác nhận. Lỗi do giám khảo đánh dấu thì đã có người xác nhận, nên mới được ghi, và một lần đánh dấu là đủ để tạo bài ôn.

**Vì sao bài ôn theo lỗi không bắt buộc?**
Bằng chứng bẫy có trọng số thấp và có thể nhiễu. Nhóm em dùng nó để gợi ý, còn việc chặn tiến độ thì chỉ dựa vào kết quả luyện tập của KP, ở slide tiếp theo.

## Chuyển slide

Slide tiếp theo nối các trạng thái này với vòng thích ứng: khi nào bài ôn trở thành bắt buộc, và hệ thống xử lý thế nào khi học viên trượt nhiều lần.
