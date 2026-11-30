# Slide 12 – Use case · Học viên: luyện tập và chấm bài

Thời lượng gợi ý: khoảng 1 phút.

## Nội dung

Đây là thư viện luyện đề. Học viên xem danh sách đề và chọn đề để làm.

**Reading và Listening.** Học viên làm bài và được chấm tự động. Sau đó học viên có thể xem lại bài làm của mình, và xem lịch sử làm bài Reading.

**Writing.** Học viên viết bài và nộp để AI chấm, rồi xem kết quả theo từng tiêu chí. Từ màn kết quả, học viên có thể viết lại bài, hoặc yêu cầu giám khảo chấm lại.

**Speaking.** Nộp bài nói để chấm luôn đi kèm bước ghi âm câu trả lời. Chấm xong, học viên xem kết quả.

Trong lúc chờ, học viên theo dõi tiến trình chấm và xem lịch sử nộp bài. Cuối cùng là bài thi thử đủ bốn kỹ năng và kết quả của bài thi thử.

Về hệ thống bên ngoài: Writing do LLM Provider chấm. Speaking dùng cả hai: Azure Speech chuyển bản ghi thành văn bản và chấm phát âm, sau đó LLM Provider chấm bốn tiêu chí và tổng hợp band. Bản ghi được lưu ở Supabase Storage.

Một điểm nhóm em lưu ý: kết quả AI chấm chỉ để học viên tham khảo, và trên màn kết quả có dòng nhắc học viên điều này.

## Chuyển slide

Bên cạnh luyện đề, học viên còn có một phần học rất lớn, đó là từ vựng.
