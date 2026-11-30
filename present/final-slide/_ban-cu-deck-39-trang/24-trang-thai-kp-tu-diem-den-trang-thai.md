# Slide 24 – Trạng thái KP · Từ điểm đến trạng thái

Thời lượng gợi ý: khoảng 1 phút 15 giây.

## Bốn trạng thái

Từ điểm ở slide trước, mỗi KP được xếp vào một trong bốn trạng thái, theo bốn dòng màu bên trái.

- **Chưa đủ dữ liệu**, màu xám: chưa đạt điều kiện ở slide 23, hệ thống chưa kết luận và chưa đặt lịch ôn.
- **Ưu tiên**, màu đỏ: điểm dưới 0.6. Đây là KP yếu, là ứng viên để sinh bài ôn, em sẽ nói ở slide 26.
- **Củng cố**, màu cam: điểm từ 0.6 đến dưới 0.8. Hệ thống hẹn ôn lại sau 3 ngày.
- **Duy trì**, màu xanh: điểm từ 0.8. Lịch ôn giãn dần 7, 14, 30, 45 rồi 60 ngày. Học viên càng trả lời đúng liên tiếp thì lịch ôn càng giãn.

## Vùng đệm 0.03

Ô bên phải phía trên: nếu điểm dao động quanh ngưỡng, KP có thể nhảy qua lại giữa hai trạng thái sau mỗi câu. Vì vậy một KP đã có trạng thái phải vượt ngưỡng thêm 0.03 mới đổi. Ví dụ KP đang Duy trì chỉ xuống Củng cố khi điểm dưới 0.77; KP đang Củng cố chỉ lên Duy trì khi điểm từ 0.83.

## Khi lâu không học

Ô bên phải phía dưới. Điểm này dễ hiểu nhầm, nên em nói kỹ: khi học viên không học thêm, điểm của KP **không tụt**. Lý do là mọi câu cũ cùng nhẹ đi một tỉ lệ, nên tỉ lệ câu đúng vẫn giữ nguyên.

Cái giảm là độ tin cậy, khoảng 2,3% mỗi ngày. Khi độ tin cậy xuống dưới 1.0, KP chuyển thẳng sang "Chưa đủ dữ liệu", chứ không tụt dần từ Duy trì xuống Củng cố rồi Ưu tiên. KP từng ở Củng cố hoặc Duy trì mà về Chưa đủ dữ liệu thì được đưa vào giỏ ôn, tối đa 10 KP, để nhắc học viên ôn lại.

Hồ sơ KP được cập nhật ngay khi học viên nộp bài. Ngoài ra mỗi ngày có một job chạy nền, cập nhật lại các KP đã hơn 24 giờ không có câu trả lời mới, nên con số trong báo cáo có thể chậm tối đa khoảng một ngày.

## Ví dụ

Dải màu vàng là một ví dụ. Hôm nay học viên đúng 3 câu bài ôn, mỗi câu trọng số 1.0. Hôm qua học viên sai 1 câu luyện tập, trọng số 0.6, sau một ngày còn khoảng 0.59. Điểm là 3 chia 3.59, khoảng 0.84. Có 4 bằng chứng trên 2 ngày nên đủ dữ liệu, và KP này ở trạng thái Duy trì.

## Nếu hội đồng hỏi

**Lịch ôn 7, 14, 30 ngày có cơ sở không?**
Đây là quy ước dựa trên nguyên tắc ôn giãn cách; nhóm đã trao đổi và được trung tâm đồng ý, nhưng chưa hiệu chỉnh bằng dữ liệu học viên thật. Ngưỡng và lịch ôn đều là cấu hình; Admin đổi được, và hệ thống tính lại trạng thái cho mọi học viên.

**Học viên không học thì điểm có tụt không?**
Không. Điểm đứng yên, chỉ độ tin cậy giảm. Ví dụ với học viên Hà và một KP "True/False/Not Given":

- Ngày 0, Hà làm bài thi 3 câu: đúng, đúng, sai, trọng số 1.0 mỗi câu. Cả 3 câu cùng một ngày nên KP vẫn "Chưa đủ dữ liệu".
- Ngày 1, Hà làm luyện tập 2 câu: đúng, sai, trọng số 0.6 mỗi câu. Câu bài thi đã cũ 1 ngày nên còn khoảng 0.977. Độ tin cậy = 3 × 0.977 + 2 × 0.6 ≈ 4.13. Phần câu đúng ≈ 2 × 0.977 + 0.6 ≈ 2.55. Điểm ≈ 2.55 / 4.13 ≈ 0.62, tức Củng cố.

Sau đó Hà không làm gì thêm:

| Ngày | Độ tin cậy | Điểm | Trạng thái |
|---|---|---|---|
| 1 | 4.13 | 0.62 | Củng cố |
| 31 | 2.07 | 0.62 | Củng cố |
| 61 | 1.03 | 0.62 | Củng cố, sát ngưỡng |
| 64 | 0.96 | 0.62 | Chưa đủ dữ liệu |

Điểm đứng yên ở 0.62; độ tin cậy giảm dần và qua mốc 1.0 vào khoảng ngày 62.

Ngày 64, Hà làm bài ôn 2 câu và đúng cả hai, trọng số 1.0 mỗi câu. Các câu cũ giờ rất nhẹ. Độ tin cậy tăng lại lên khoảng 2.96, còn điểm nhảy lên khoảng 0.88, tức Duy trì, vì câu mới nặng còn câu sai từ ngày 0 gần như không còn kéo điểm xuống.

Tóm lại: thời gian trôi thì điểm đứng yên, độ tin cậy giảm; có câu mới thì điểm nghiêng về câu mới, độ tin cậy tăng lên. Các con số này nhóm em tính tay theo công thức, làm tròn hai chữ số.

**Học viên có thấy điểm này không?**
Có. Trang báo cáo cho học viên thấy KP nào đang Ưu tiên, Củng cố hay Duy trì, và band ước tính theo từng kỹ năng.

## Chuyển slide

Ngoài việc biết KP nào yếu, hệ thống còn biết học viên sai theo kiểu nào. Em xin chuyển sang luồng mã lỗi.
