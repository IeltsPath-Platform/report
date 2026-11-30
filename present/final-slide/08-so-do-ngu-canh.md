# Slide 08 – Sơ đồ ngữ cảnh hệ thống

Thời lượng gợi ý: khoảng 1 phút 30 giây.

## Cách đọc hình

Ở giữa là IELTSPath; bên trái, các hộp xanh là 6 vai trò người dùng; bên phải, các hộp xám là 7 dịch vụ bên ngoài. Mũi tên liền màu xanh là dữ liệu đi vào IELTSPath, còn mũi tên nét đứt màu nâu là dữ liệu IELTSPath trả ra hoặc gửi đi.

## Sáu vai trò người dùng (bên trái, từ trên xuống)

**Học viên** gửi vào đăng ký, đăng nhập, câu trả lời, bài luận, bản ghi âm, mã kích hoạt, nước đi trong game và bài đăng cộng đồng. Học viên nhận về khóa học, bài học, bài luyện và bài kiểm tra, kết quả, phản hồi, tiến độ và thông báo.

**Tác giả nội dung** đưa vào khóa học, điểm kiến thức, câu hỏi, bài học, bài kiểm tra, từ vựng, video, và yêu cầu AI soạn nháp. Tác giả nhận về danh sách nội dung, bản xem trước và bản nháp AI để duyệt.

**Giám khảo** nhận bài Writing, Speaking cần chấm và lời nhắc hạn chấm. Giám khảo gửi lại điểm và nhận xét.

**Quản trị viên** chỉ quản lý hệ thống và người dùng: vai trò, điều chỉnh điểm, kiểm duyệt và cấu hình hệ thống. Quản trị viên không làm nghiệp vụ IELTS.

**Quản lý sales** tạo gói, sản phẩm mã, lô mã, phân bổ và thu hồi mã. Quản lý sales xem được tồn kho mã và xuất file CSV.

**Nhân viên sales** gửi yêu cầu cấp mã kích hoạt, nhận mã và xem các mã mình đã cấp.

Không có luồng tiền nào đi qua hệ thống.

## Bảy dịch vụ bên ngoài (bên phải, từ trên xuống)

Ở phía này, IELTSPath là bên gọi đi.

- **Google Identity** dùng để đăng nhập bằng Google.
- **Email Service** gửi email xác thực, email mật khẩu và thông báo chấm bài.
- **LLM Provider** chấm Writing, Speaking và soạn nháp nội dung.
- **Azure Speech** trả về transcript và điểm phát âm.
- **Supabase Storage** lưu âm thanh, hình ảnh, bản ghi và slide.
- **Firebase Cloud Messaging** gửi thông báo đẩy.
- **YouTube** phát video học từ vựng.

## Điểm nhấn

Nhóm em không tự làm AI hay hạ tầng thông báo. Nhóm xác định rõ đầu vào, đầu ra với từng dịch vụ, và tích hợp đúng chỗ.

## Chuyển slide

Sau khi thấy các vai trò ở mức tổng quan, em xin đi vào từng nhóm use case, bắt đầu với Khách, tức là Guest.
