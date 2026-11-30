# Slide 29 – Swimlane · Chấm Speaking

Thời lượng gợi ý: khoảng 1 phút.

## Mở đầu

Đây là luồng chấm Speaking. Ba bên tham gia là học viên, hệ thống IELTSPath, và phần chấm bằng AI.

## Luồng chính

Học viên đồng ý điều khoản rồi thu âm câu trả lời. Hệ thống kiểm tra học viên có được nộp không, tức là chức năng chấm đang bật và chưa vượt giới hạn trong ngày. Sau đó hệ thống kiểm tra bản ghi âm đã tới nơi chưa.

Hệ thống nhận bản ghi và chấm ở chế độ nền. AI nghe câu trả lời và chấm Speaking.

Chấm xong, hệ thống kiểm tra học viên có đủ điểm không. Nếu đủ, hệ thống trừ điểm, hiện band và nhận xét, và học viên đọc nhận xét.

## Các trường hợp ngoại lệ

- Nếu không được nộp, hệ thống nói rõ lý do: chức năng chấm đang tắt, hoặc đã hết giới hạn trong ngày.
- Nếu bản ghi gửi bị lỗi, hệ thống yêu cầu học viên gửi lại.
- Nếu AI không nghe thấy giọng nói, hệ thống báo cho học viên.
- Nếu AI chấm không được, hệ thống không trừ điểm và chuyển bài cho giám khảo chấm.
- Nếu chấm xong mà học viên chưa đủ điểm, hệ thống giữ kết quả cho tới khi học viên đủ điểm.

Cũng như Writing, AI có thể chấm sai nên kết quả có ghi chú là chỉ để tham khảo. Khi AI lỗi thì đã có giám khảo chấm, và học viên không mất điểm.

## Chuyển slide

Đó là các luồng nghiệp vụ chính. Tiếp theo em trình bày hệ thống được triển khai như thế nào, ở slide kiến trúc deployment.
