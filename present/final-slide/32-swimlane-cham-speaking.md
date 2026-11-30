# Slide 32 – Swimlane · Chấm Speaking

Thời lượng gợi ý: khoảng 1 phút.

## Mở đầu

Đây là luồng chấm Speaking. Ba bên tham gia: học viên, hệ thống IELTSPath, và phần chấm bằng AI.

## Luồng chính

Học viên đồng ý điều khoản rồi thu âm câu trả lời. Hệ thống kiểm tra học viên có được nộp không, tức là chức năng chấm đang bật và chưa vượt giới hạn trong ngày. Sau đó hệ thống kiểm tra bản ghi âm đã tới nơi chưa.

Hệ thống nhận bản ghi và chấm ở chế độ nền. AI nghe câu trả lời và chấm Speaking.

Chấm xong, hệ thống kiểm tra học viên có đủ điểm không. Nếu đủ, hệ thống trừ điểm, hiện band và nhận xét.

## Các trường hợp ngoại lệ

- Không được nộp: hệ thống nói rõ lý do, là chức năng chấm đang tắt hoặc đã hết giới hạn trong ngày.
- Bản ghi gửi bị lỗi: yêu cầu học viên gửi lại.
- AI không nghe thấy giọng nói: hệ thống báo cho học viên.
- AI chấm không được: hệ thống không trừ điểm và chuyển bài cho giám khảo chấm.
- Chấm xong mà học viên chưa đủ điểm: hệ thống giữ kết quả cho tới khi học viên đủ điểm.

Cũng như Writing, AI có thể chấm sai nên kết quả có ghi chú chỉ để tham khảo. Khi AI lỗi thì đã có giám khảo chấm, và học viên không mất điểm.

## Chuyển slide

Đó là các luồng nghiệp vụ chính. Tiếp theo em trình bày một vấn đề kỹ thuật của kiến trúc nhiều service: đồng bộ dữ liệu giữa các service.

## Nếu hội đồng hỏi

**Speaking được chấm bằng những gì?**
Azure Speech chuyển bản ghi thành văn bản và chấm phát âm, sau đó LLM chấm theo 4 tiêu chí và tổng hợp band.
