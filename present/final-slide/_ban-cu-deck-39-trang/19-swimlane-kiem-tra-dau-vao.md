# Slide 19 – Swimlane · Kiểm tra đầu vào: bắt đầu

Thời lượng gợi ý: khoảng 1 phút.

## Mở đầu

Đây là luồng kiểm tra đầu vào, phần bắt đầu, tính từ lúc học viên mở bài test cho tới lúc nộp bài. Luồng có hai bên tham gia: học viên, và hệ thống IELTSPath.

## Luồng chính

Học viên mở bài test và trả lời một khảo sát ngắn. Hệ thống lưu mục tiêu học của học viên rồi hiện các cấp độ bài test để học viên chọn.

Sau khi học viên chọn cấp độ, hệ thống kiểm tra hai điều: hôm nay học viên còn lượt làm không, và cấp độ đó đã có đề chưa. Nếu cả hai đều có, hệ thống giao bài test.

Học viên làm lần lượt Listening, Reading và Writing, sau đó thu âm phần trả lời Speaking. Cuối cùng học viên nộp bài, và bài được chuyển sang bước chấm điểm.

## Các trường hợp ngoại lệ

- Nếu hôm nay đã hết lượt, hệ thống báo cho học viên khi nào được làm lần tiếp theo.
- Nếu cấp độ đã chọn chưa có đề, hệ thống yêu cầu học viên chọn cấp độ khác.
- Nếu học viên thoát ra giữa chừng, hệ thống lưu câu trả lời để làm tiếp sau. Nếu học viên huỷ bài thì không bị mất lượt.
- Nếu máy của học viên không thu âm được, hệ thống bỏ qua phần Speaking và học viên đi thẳng tới bước nộp bài.

## Chuyển slide

Sau khi có kết quả đầu vào, học viên bắt đầu học theo lộ trình. Slide tiếp theo là luồng học một bài.
