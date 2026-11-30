# Slide 23 – Trạng thái KP · Từ câu trả lời đến điểm

Thời lượng gợi ý: khoảng 1 phút 30 giây.

## Mở đầu

Ở slide trước em nói hệ thống phát hiện chỗ yếu của học viên. Slide này giải thích chỗ yếu đó được đo thế nào.

Mỗi câu hỏi gắn với một hoặc vài điểm kiến thức, nhóm em gọi là KP. Mỗi lần học viên trả lời, hệ thống ghi một bằng chứng đúng hoặc sai cho từng KP của câu đó. Điểm của một KP được tính từ các bằng chứng này qua ba bước.

## Ba bước tính điểm

**Bước 1, chọn bằng chứng.** Hệ thống chỉ lấy 8 bằng chứng gần nhất, trong đó tối đa 3 câu luyện tập, để luyện tập dễ không đẩy điểm lên quá nhanh. Nếu học viên làm lại cùng một câu trong vòng 7 ngày thì chỉ tính lần đầu, để tránh việc nhớ đáp án.

**Bước 2, gán trọng số.** Mỗi bằng chứng có trọng số theo nguồn, và trọng số giảm một nửa sau mỗi 30 ngày. Bằng chứng càng cũ thì càng ít ảnh hưởng.

**Bước 3, tính điểm.** Điểm là tổng trọng số của các câu đúng chia cho tổng trọng số. Kết quả nằm từ 0 đến 1.

## Trọng số theo nguồn

Hàng ô phía dưới là trọng số. Bài thi, bài ôn và câu dò kiến thức nền nặng nhất, 1.0. Giám khảo chấm Writing là 0.75. Bài tập và luyện tập là 0.6. Writing và Speaking do AI chấm là 0.5. Nhẹ nhất là bẫy mã lỗi, 0.3, em sẽ nói ở slide 25.

## Độ tin cậy và điều kiện đủ dữ liệu

Dải màu vàng: ngoài điểm, hệ thống còn tính độ tin cậy, là tổng trọng số của mọi bằng chứng. Điểm cho biết học viên nắm KP đến đâu; độ tin cậy cho biết hệ thống có đủ bằng chứng để tin con số đó không.

Hệ thống chỉ xếp trạng thái khi có ít nhất 3 bằng chứng, trên ít nhất 2 ngày khác nhau, và độ tin cậy từ 1.0. Nếu chưa đủ, KP ở trạng thái "Chưa đủ dữ liệu". Như vậy hệ thống không kết luận vội khi học viên mới làm một, hai câu. Ví dụ học viên làm 3 câu trong cùng một ngày thì vẫn là "Chưa đủ dữ liệu", vì chưa trải qua 2 ngày.

## Nếu hội đồng hỏi

**Vì sao không dùng tỉ lệ câu đúng đơn giản?**
Tỉ lệ đúng trên toàn bộ lịch sử phản ánh quá khứ nhiều hơn hiện tại, và bị đẩy lên khi học viên làm nhiều câu dễ. Cửa sổ 8 câu, giới hạn câu luyện tập và trọng số giảm theo thời gian giúp điểm phản ánh trình độ gần đây.

**Các con số này lấy từ đâu?**
Đây là tham số cấu hình của learning-service, không viết cứng trong code. Ngưỡng xếp trạng thái thì Admin chỉnh được trên hệ thống. Các ngưỡng và luật này nhóm đã trao đổi và được trung tâm IELTS Space đồng ý. Tuy vậy, các con số chưa được hiệu chỉnh bằng dữ liệu học viên thật; khi có dữ liệu, nhóm sẽ chỉnh lại.

**Vì sao là 30 ngày, vì sao giảm theo dạng mũ?**
Đây là tham số khởi điểm, chọn theo tài liệu tham khảo của mentor và đã được trung tâm đồng ý. Giảm theo dạng mũ là một mô hình quen thuộc cho việc quên. Nó mượt: không có chuyện câu ở ngày 29 còn nặng đủ mà sang ngày 30 thì mất hẳn. Nó cũng đơn giản, chỉ có một tham số là chu kỳ 30 ngày. Cụ thể, mỗi ngày trọng số còn khoảng 97,7%, tức giảm theo tỉ lệ chứ không trừ đi một lượng cố định. Số 30 chưa được hiệu chỉnh bằng dữ liệu thật; đó là bước làm tiếp khi có đủ dữ liệu.

**Công thức này có đúng không?**
Về tính toán thì đúng, và đã có kiểm thử tự động: trọng số đúng bằng một nửa khi tròn 30 ngày, một phần tư khi 60 ngày. Về mặt sư phạm thì nhóm chưa kiểm chứng. Muốn kiểm chứng cần dữ liệu thật: so điểm hệ thống dự đoán với việc học viên làm đúng hay sai ở câu tiếp theo, và thử vài chu kỳ khác nhau như 14, 30, 60 ngày để xem chu kỳ nào dự đoán tốt hơn.

**Có bị lợi dụng bằng cách làm nhiều câu dễ không?**
Có hai chốt chặn: trong 8 câu gần nhất chỉ tính tối đa 3 câu luyện tập, và cùng một câu hỏi làm lại trong 7 ngày chỉ tính lần đầu.

Không nên nói công thức đã được kiểm chứng trên dữ liệu thật, hay có độ chính xác cụ thể, và cũng không nên gọi đây là mô hình học máy. Đây là luật có công thức rõ ràng, nên giải thích được kết quả cho từng học viên.

## Chuyển slide

Có điểm rồi, slide tiếp theo là cách hệ thống đổi điểm thành trạng thái của KP.
