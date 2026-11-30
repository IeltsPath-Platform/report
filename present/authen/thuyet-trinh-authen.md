# Thuyết trình: Xác thực và quản lý tài khoản (Authentication)

Hệ thống IELTSPath (giao diện: The IELTS Space)

## Nội dung

0. Mở đầu
1. Bức tranh tổng thể
2. Đăng ký
3. Xác minh email
4. Đăng nhập bằng email và mật khẩu
5. Đăng nhập bằng Google
6. Duy trì phiên đăng nhập
7. Phân quyền
8. Đăng xuất và quản lý thiết bị
9. Quên mật khẩu và đặt lại mật khẩu
10. Đổi mật khẩu
11. Tạo mật khẩu lần đầu cho tài khoản Google
12. Xác thực lại và gỡ liên kết Google
13. Xóa tài khoản
14. Quản trị tài khoản
15. Nhật ký và email thông báo
16. Sự cố hạ tầng
17. Tổng kết
18. Câu hỏi thường gặp khi bảo vệ

---

## 0. Mở đầu

> "Kính chào thầy cô và các bạn. Nhóm em xây dựng IELTSPath, một nền tảng học IELTS trực tuyến: học theo lộ trình, luyện đề bốn kỹ năng, làm bài thi, được chấm bài, học từ vựng, chơi game và trao đổi trong cộng đồng.
>
> Phần đầu tiên em trình bày là xác thực và quản lý tài khoản. Đây là cánh cửa của cả hệ thống: mọi chức năng phía sau đều cần biết **người đang dùng là ai** và **họ được phép làm gì**."

Em đi theo đúng vòng đời của một tài khoản: sinh ra, được xác minh, đăng nhập, duy trì phiên, bảo vệ, rồi bị khóa hoặc bị xóa.

---

## 1. Bức tranh tổng thể

> "Hệ thống được chia thành nhiều dịch vụ nhỏ (microservices). Mọi yêu cầu từ trình duyệt đều phải đi qua một cửa duy nhất là **API Gateway**. Gateway giống bảo vệ ở cổng: kiểm tra vé, rồi mới cho vào bên trong."

### Các thành phần tham gia

| Thành phần         | Vai trò trong xác thực                                                           |
| ------------------ | -------------------------------------------------------------------------------- |
| Trang web          | Biểu mẫu đăng ký, đăng nhập, hồ sơ; giữ phiên đăng nhập                          |
| API Gateway        | Kiểm tra vé, chặn truy cập trái phép, giới hạn tần suất                          |
| Dịch vụ người dùng | Quản lý tài khoản, mật khẩu, phiên, vai trò                                      |
| Dịch vụ thông báo  | Gửi email xác minh, đặt lại mật khẩu, cảnh báo bảo mật                           |
| Cơ sở dữ liệu      | Lưu tài khoản và phiên                                                           |
| Redis              | Bộ nhớ nhanh: đếm lần đăng nhập sai, danh sách phiên đã thu hồi, mã dùng một lần |

### Sáu vai trò

| Vai trò              | Là ai                                                        |
| -------------------- | ------------------------------------------------------------ |
| Học viên             | Người dùng chính. Đăng ký công khai chỉ tạo được vai trò này |
| Quản trị viên        | Quản trị hệ thống và tài khoản                               |
| Tác giả nội dung     | Soạn bài học, đề thi                                         |
| Giám khảo            | Chấm bài                                                     |
| Nhân viên kinh doanh | Cấp mã kích hoạt                                             |
| Quản lý kinh doanh   | Quản lý gói và nhân viên kinh doanh                          |

### Trạng thái tài khoản

| Trạng thái     | Ý nghĩa                         | Đăng nhập được?  |
| -------------- | ------------------------------- | ---------------- |
| ACTIVE         | Đang hoạt động bình thường      | Được             |
| INACTIVE       | Bị vô hiệu hóa                  | Không            |
| LOCKED         | Bị quản trị viên khóa           | Không            |
| PENDING_VERIFY | Chưa được kích hoạt             | Không            |
| DELETED        | Đã xóa, chỉ còn dấu vết ẩn danh | Không, vĩnh viễn |

Lưu ý khi nói: **"chưa xác minh email" khác với trạng thái LOCKED**. Tài khoản mới đăng ký ở trạng thái ACTIVE và đăng nhập được ngay, chỉ bị hạn chế một số thao tác cho đến khi xác minh.

### Từng trạng thái hoạt động thế nào

| Việc                     | ACTIVE                       | INACTIVE          | LOCKED            | PENDING_VERIFY    | DELETED           |
| ------------------------ | ---------------------------- | ----------------- | ----------------- | ----------------- | ----------------- |
| Đăng nhập bằng mật khẩu  | Được                         | Không             | Không             | Không             | Không             |
| Đăng nhập bằng Google    | Được (chỉ Học viên)          | Không             | Không             | Không             | Không             |
| Giữ phiên đang đăng nhập | Được                         | Bị đăng xuất ngay | Bị đăng xuất ngay | Bị đăng xuất ngay | Bị đăng xuất ngay |
| Quên / đặt lại mật khẩu  | Được                         | Không             | Không             | Không             | Không             |
| Gửi lại email xác minh   | Được                         | Không             | Không             | Không             | Không             |
| Hồ sơ công khai          | Hiển thị theo quyền riêng tư | Ẩn                | Ẩn                | Ẩn                | Ẩn                |
| Dữ liệu tài khoản        | Giữ                          | Giữ               | Giữ               | Giữ               | Xóa hoặc ẩn danh  |
| Mở lại được không        |                              | Được              | Được              | Được              | **Không bao giờ** |

#### ACTIVE: đang hoạt động

- **Vào trạng thái này khi:** tự đăng ký, đăng nhập Google lần đầu, quản trị viên tạo tài khoản, hoặc quản trị viên mở lại.
- Dùng đầy đủ chức năng theo vai trò. Riêng một số thao tác còn đòi xác minh email (mục 3).
- Chỉ giám khảo ACTIVE mới nằm trong danh sách giám khảo nhận việc.
- Màn hình quản trị ghi: "Hoạt động".

> "Đây là trạng thái bình thường. Đăng ký xong là vào ngay trạng thái này."

#### INACTIVE: ngưng sử dụng

- **Vào trạng thái này khi:** quản trị viên bấm vô hiệu hóa hoặc đổi trạng thái.
- Mọi phiên bị thu hồi ngay, kể cả đang dùng dở.
- Đăng nhập bằng mật khẩu chỉ thấy "Email hoặc mật khẩu không đúng"; bằng Google thấy "Tài khoản không còn hoạt động nên không thể đăng nhập bằng Google."
- Xin quên mật khẩu vẫn thấy thông báo như thường nhưng không có thư nào được gửi. Liên kết đặt lại đã gửi trước đó cũng bị từ chối.
- Dữ liệu giữ nguyên. Mở lại thì người dùng đăng nhập lại và dùng tiếp.
- Màn hình quản trị ghi: "Ngừng".

> "Dùng khi tạm ngưng một tài khoản, ví dụ nhân viên nghỉ việc. Không xóa gì cả."

#### LOCKED: bị khóa

- **Vào trạng thái này khi:** quản trị viên khóa, có hộp hỏi lại trước khi khóa.
- Tác động giống hệt INACTIVE. Khác nhau ở **ý nghĩa**, và lịch sử đăng nhập ghi lý do "tài khoản bị khóa" thay vì "không hoạt động".
- **Nhập sai mật khẩu nhiều lần không làm tài khoản thành LOCKED.** Đó chỉ là chặn tạm 15 phút (mục 4), tự hết, trạng thái vẫn là ACTIVE.
- Màn hình quản trị ghi: "Bị khóa".

> "LOCKED là quyết định của con người, thường do vi phạm. Còn chặn do dò mật khẩu là phản ứng tự động và tạm thời của hệ thống."

#### PENDING_VERIFY: chờ xác minh

- Là trạng thái **dự phòng**: không bước nào trong đăng ký, Google hay tạo tài khoản sinh ra nó. Việc xác minh email được theo dõi riêng, không qua trạng thái.
- Màn hình quản trị không cho chọn trạng thái này, chỉ hiển thị nếu tài khoản đang mang nó.
- Tài khoản ở trạng thái này không đăng nhập được; lịch sử ghi lý do "chưa xác minh". Quản trị viên chuyển sang ACTIVE để dùng.
- Màn hình quản trị ghi: "Chờ xác minh".

#### DELETED: đã xóa

- **Vào trạng thái này khi:** Học viên tự xóa tài khoản (mục 13). Đây là con đường duy nhất; quản trị viên không đặt tay được.
- Bản ghi chỉ còn là dấu vết ẩn danh: email được thay bằng địa chỉ giả, tên thành "Người dùng đã xóa", số điện thoại và mật khẩu bị bỏ.
- Không khôi phục, không sửa thông tin, không đổi vai trò, không đặt lại mật khẩu được. Bấm vô hiệu hóa lên nó cũng không làm gì.
- Email cũ được giải phóng, đăng ký lại sẽ là tài khoản hoàn toàn mới.

> "Giữ lại một dấu vết ẩn danh để các dữ liệu cần đối soát, như lịch sử giao dịch, không bị mồ côi."

### Chuyển đổi giữa các trạng thái

| Từ                               | Sang                 | Ai làm                                             |
| -------------------------------- | -------------------- | -------------------------------------------------- |
| (chưa có)                        | ACTIVE               | Người dùng đăng ký, Google, hoặc quản trị viên tạo |
| ACTIVE                           | INACTIVE hoặc LOCKED | Quản trị viên                                      |
| INACTIVE, LOCKED, PENDING_VERIFY | ACTIVE               | Quản trị viên                                      |
| INACTIVE                         | LOCKED, và ngược lại | Quản trị viên                                      |
| ACTIVE                           | DELETED              | Chính Học viên                                     |
| DELETED                          | Không đi đâu nữa     |                                                    |

Chốt an toàn: quản trị viên không tự khóa hay vô hiệu hóa chính mình, và không thể vô hiệu hóa quản trị viên đang hoạt động cuối cùng.

### Hai loại "vé"

> "Sau khi đăng nhập, người dùng nhận hai tấm vé."

- **Vé vào cửa (access token):** sống 1 giờ, gửi kèm mỗi yêu cầu. Trên vé ghi người dùng là ai, vai trò gì, thuộc phiên nào, và được ký số nên không sửa được.
- **Vé gia hạn (refresh token):** sống 7 ngày, chỉ dùng để đổi vé vào cửa mới. Trình duyệt cất nó trong cookie mà mã JavaScript không đọc được. Cơ sở dữ liệu chỉ lưu bản băm.

> "Vé vào cửa ngắn hạn để nếu bị lộ thì thiệt hại có giới hạn. Vé gia hạn để người dùng không phải đăng nhập lại mỗi giờ."

---

## 2. Đăng ký

### Luồng chính

1. Người dùng mở cửa sổ đăng ký, nhập **họ tên, email, mật khẩu, xác nhận mật khẩu**.
2. Trang web kiểm tra ngay tại chỗ, lỗi hiện đỏ dưới từng ô.
3. Máy chủ kiểm tra lại toàn bộ, vì không được tin dữ liệu từ trình duyệt.
4. Tạo tài khoản vai trò Học viên, trạng thái ACTIVE, email chưa xác minh. Mật khẩu được băm một chiều bằng BCrypt.
5. Tạo liên kết xác minh và xếp email vào hàng đợi gửi.
6. Trang web **tự đăng nhập luôn** và đưa người dùng vào trong.

> "Mật khẩu không bao giờ được lưu nguyên văn. Kể cả người quản trị cơ sở dữ liệu cũng không biết mật khẩu của người dùng."

### Quy tắc mật khẩu (dùng chung cho đăng ký, đặt lại, đổi, tạo mới)

- Từ 8 ký tự, tối đa 72 byte (chữ có dấu chiếm nhiều byte hơn).
- Không nằm trong danh sách mật khẩu phổ biến.
- Không trùng với phần tên trong email, họ tên hoặc số điện thoại.
- Không phải một ký tự lặp lại (`aaaaaaaa`) hay chuỗi liên tiếp (`12345678`, `abcdefgh`, `87654321`).

### Các trường hợp

| Tình huống                                       | Hệ thống xử lý                                  | Người dùng thấy                                                  |
| ------------------------------------------------ | ----------------------------------------------- | ---------------------------------------------------------------- |
| Bỏ trống họ tên, email, mật khẩu hoặc ô xác nhận | Chặn tại trang web                              | Lỗi đỏ dưới ô, form rung                                         |
| Email sai định dạng                              | Chặn ở web và máy chủ                           | Lỗi dưới ô email                                                 |
| Họ tên quá 150 ký tự                             | Chặn                                            | "Họ tên không được vượt quá 150 ký tự"                           |
| Mật khẩu ngắn hơn 8 hoặc quá dài                 | Chặn                                            | "Mật khẩu phải có từ 8 đến 72 ký tự."                            |
| Hai ô mật khẩu không khớp                        | Chặn tại web                                    | "Mật khẩu xác nhận không khớp."                                  |
| Mật khẩu quá phổ biến                            | Máy chủ từ chối                                 | "Mật khẩu này quá phổ biến, hãy chọn mật khẩu khác." ngay dưới ô |
| Mật khẩu trùng thông tin tài khoản               | Máy chủ từ chối                                 | Thông báo dưới ô mật khẩu                                        |
| Mật khẩu quá đơn giản                            | Máy chủ từ chối                                 | "Mật khẩu quá đơn giản..."                                       |
| Mật khẩu mắc nhiều lỗi cùng lúc                  | Trả về đủ các lý do                             | Hiện gộp tất cả                                                  |
| Email đã có người dùng                           | Từ chối                                         | "Email đã tồn tại: ..."                                          |
| Cùng email nhưng khác chữ hoa, thừa khoảng trắng | Được chuẩn hóa nên vẫn tính là trùng            | Như trên                                                         |
| Số điện thoại sai (không phải 8 đến 15 chữ số)   | Từ chối                                         | "Số điện thoại không hợp lệ"                                     |
| Số điện thoại đã có người dùng                   | Từ chối                                         | "Số điện thoại đã tồn tại: ..."                                  |
| Cố tự gán vai trò khác khi đăng ký               | Máy chủ từ chối, chỉ cho Học viên               | Không tạo được tài khoản                                         |
| Bấm nút nhiều lần                                | Nút bị khóa khi đang gửi                        | "Đang xử lý…"                                                    |
| Hai yêu cầu cùng email đến đúng cùng lúc         | Cơ sở dữ liệu chỉ cho một tài khoản             | Yêu cầu còn lại báo lỗi                                          |
| Gửi dồn dập                                      | Gateway giới hạn tần suất                       | "Bạn thao tác quá nhanh. Vui lòng thử lại sau ít giây."          |
| Tạo được tài khoản nhưng bước tự đăng nhập lỗi   | Tài khoản vẫn tồn tại                           | Báo lỗi; đăng nhập lại là vào được                               |
| Dịch vụ email đang tạm dừng                      | Tài khoản vẫn tạo, email nằm chờ trong hàng đợi | Đăng ký thành công, email đến muộn                               |

Số điện thoại không có trên form đăng ký của web, nhưng máy chủ vẫn kiểm tra nếu được gửi lên.

---

## 3. Xác minh email

> "Đăng ký xong chưa chứng minh được email đó là của mình. Vì vậy hệ thống gửi một liên kết xác minh."

### Luồng chính

1. Email chứa liên kết, hiệu lực **60 phút**, dùng **một lần**.
2. Người dùng bấm liên kết, trang xác minh tự gửi mã lên máy chủ.
3. Mã được xóa khỏi thanh địa chỉ để không lọt vào lịch sử duyệt web.
4. Email được đánh dấu đã xác minh, các dịch vụ khác được báo tin.

### Chưa xác minh thì sao?

- Vẫn đăng nhập và học bình thường.
- **Không** nhập được mã kích hoạt gói: "Vui lòng xác minh email trước khi nhập mã kích hoạt".
- **Không** đổi được mật khẩu, không tạo được mật khẩu lần đầu.
- Trang hồ sơ hiện băng cảnh báo "Email chưa được xác minh" kèm nút gửi lại.

### Các trường hợp

| Tình huống                                                                       | Hệ thống xử lý            | Người dùng thấy                                                    |
| -------------------------------------------------------------------------------- | ------------------------- | ------------------------------------------------------------------ |
| Liên kết đúng, còn hạn                                                           | Xác minh                  | "Xác minh email thành công" và nút Đăng nhập                       |
| Liên kết thiếu mã                                                                | Không gửi gì lên máy chủ  | "Liên kết xác minh không đầy đủ..."                                |
| Mã sai hoặc bị sửa                                                               | Từ chối                   | "Liên kết xác minh không hợp lệ"                                   |
| Quá 60 phút                                                                      | Từ chối                   | "Liên kết xác minh đã hết hạn hoặc đã được sử dụng"                |
| Bấm lại liên kết đã dùng                                                         | Từ chối                   | Như trên                                                           |
| Dùng liên kết cũ sau khi đã gửi lại                                              | Liên kết cũ đã bị vô hiệu | Như trên                                                           |
| Xin gửi lại                                                                      | Tạo liên kết mới          | "Nếu email chưa được xác minh, liên kết xác minh mới sẽ được gửi." |
| Xin gửi lại trong vòng 60 giây                                                   | Âm thầm bỏ qua            | Vẫn thông báo như trên                                             |
| Xin gửi lại cho email không tồn tại, đã xác minh, hoặc không ở trạng thái ACTIVE | Âm thầm bỏ qua            | Vẫn thông báo như trên                                             |
| Gọi gửi lại không thành công (mạng, quá tần suất)                                |                           | "Không gửi được email xác minh. Thử lại sau ít phút."              |
| Liên kết hỏng, muốn lấy cái mới                                                  |                           | Trang hướng dẫn đăng nhập rồi gửi lại từ hồ sơ                     |

> "Nút gửi lại luôn trả lời giống nhau để kẻ xấu không dùng nó dò xem email nào đã đăng ký."

Ngoài cách bấm liên kết, email cũng được coi là đã xác minh khi người dùng **đặt lại mật khẩu thành công** hoặc **đăng nhập bằng Google**, vì cả hai đều chứng minh quyền sở hữu hộp thư.

---

## 4. Đăng nhập bằng email và mật khẩu

### Luồng chính

1. Nhập email, mật khẩu.
2. Máy chủ kiểm tra bộ đếm chống dò mật khẩu.
3. Tìm tài khoản, kiểm tra trạng thái, so mật khẩu với bản băm.
4. Đúng: cấp hai vé, mở một **phiên mới** gắn với thiết bị, ghi lịch sử đăng nhập.
5. Trang web đưa người dùng đến đúng nơi theo vai trò.

| Vai trò                        | Nơi đến sau khi đăng nhập                                      |
| ------------------------------ | -------------------------------------------------------------- |
| Quản trị viên                  | Khu quản trị                                                   |
| Tác giả nội dung               | Khu soạn nội dung                                              |
| Giám khảo                      | Khu chấm bài                                                   |
| Quản lý / Nhân viên kinh doanh | Khu quản lý gói / cấp mã                                       |
| Học viên                       | Trang đang muốn vào trước đó, nếu không có thì trang tổng quan |

### Các trường hợp

| Tình huống                                          | Hệ thống xử lý               | Người dùng thấy                  |
| --------------------------------------------------- | ---------------------------- | -------------------------------- |
| Bỏ trống ô                                          | Chặn tại web                 | Lỗi dưới ô                       |
| Email không tồn tại                                 | Từ chối                      | "Email hoặc mật khẩu không đúng" |
| Sai mật khẩu                                        | Từ chối, tăng bộ đếm         | Cùng câu trên                    |
| Tài khoản LOCKED, INACTIVE, PENDING_VERIFY, DELETED | Từ chối                      | Cùng câu trên                    |
| Tài khoản chỉ dùng Google, chưa có mật khẩu         | Từ chối                      | Cùng câu trên                    |
| Email gõ chữ hoa hoặc thừa khoảng trắng             | Được chuẩn hóa               | Đăng nhập bình thường            |
| Email chưa xác minh                                 | Vẫn cho đăng nhập            | Vào được, có băng nhắc ở hồ sơ   |
| Đã đăng nhập mà mở lại trang đăng nhập              | Chuyển hướng                 | Về trang chính theo vai trò      |
| Đăng nhập trên nhiều thiết bị                       | Mỗi thiết bị một phiên riêng | Đều hoạt động                    |

> "Mọi lý do thất bại đều trả cùng một câu, và máy chủ cố tình tốn thời gian xử lý như nhau kể cả khi email không tồn tại. Nhờ vậy kẻ tấn công không suy ra được tài khoản nào có thật, dù nhìn thông báo hay đo thời gian phản hồi. Quản trị viên thì vẫn thấy lý do thật trong lịch sử đăng nhập."

### Chống dò mật khẩu (brute force)

| Ngưỡng                                                            | Hệ quả                                       |
| ----------------------------------------------------------------- | -------------------------------------------- |
| 5 lần sai cho cùng **email + địa chỉ mạng** trong 15 phút         | Chặn cặp đó đến hết cửa sổ, kể cả nhập đúng  |
| Hơn 20 lần sai cho cùng **một email** từ nhiều nơi                | Bắt chờ tăng dần: 1, 2, 4, rồi tối đa 8 giây |
| 20 lần sai từ **một địa chỉ mạng** trong 1 phút                   | Chặn địa chỉ đó trong phần còn lại của phút  |
| Gateway: gửi quá nhanh (đợt 5 yêu cầu, sau đó 1 yêu cầu mỗi giây) | "Bạn thao tác quá nhanh..."                  |

Khi bị chặn, người dùng thấy: **"Bạn đã thử đăng nhập sai quá nhiều lần. Vui lòng thử lại sau."**

- Đăng nhập thành công thì bộ đếm của cặp email và địa chỉ đó được xóa.
- Đặt lại mật khẩu **không** xóa bộ đếm: nếu đang bị chặn thì vẫn phải chờ hết thời gian.

> "Có ba lớp vì có ba kiểu tấn công: dò một tài khoản, dùng nhiều máy dò một tài khoản, và một máy dò nhiều tài khoản."

---

## 5. Đăng nhập bằng Google

> "Người dùng không cần nhớ thêm mật khẩu. Google xác nhận danh tính, còn hệ thống tự kiểm tra lại lời xác nhận đó."

### Luồng chính

1. Trang web xin máy chủ một **mã dùng một lần** (hiệu lực 5 phút) rồi hiện nút Google.
2. Người dùng chọn tài khoản Google. Google trả về một giấy xác nhận có chữ ký.
3. Máy chủ kiểm tra: chữ ký thật của Google, đúng ứng dụng của nhóm, còn mới (trong khoảng 5 phút), email đã được Google xác minh, mã dùng một lần chưa bị dùng.
4. Xử lý theo tình trạng tài khoản.

### Bốn tình huống tài khoản

| Tình huống                              | Hệ thống xử lý                                                                                                           |
| --------------------------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| Google này đã liên kết từ trước         | Đăng nhập thẳng                                                                                                          |
| Email chưa có tài khoản                 | Tạo Học viên mới, không mật khẩu, email xem như đã xác minh. Tên lấy từ Google, nếu không dùng được thì lấy phần trước @ |
| Email đã có tài khoản **đã xác minh**   | Liên kết thêm Google, giữ nguyên mật khẩu, gửi email báo "đã liên kết Google"                                            |
| Email đã có tài khoản **chưa xác minh** | **Xóa mật khẩu cũ**, đăng xuất các phiên cũ, đánh dấu đã xác minh, rồi liên kết                                          |

> "Trường hợp cuối là điểm bảo mật đáng chú ý. Kẻ xấu có thể đăng ký trước bằng email của người khác và đặt mật khẩu, chờ chủ thật đăng nhập Google để dùng chung tài khoản. Vì chưa ai chứng minh sở hữu email, khi Google chứng minh được thì mật khẩu cũ phải bị loại bỏ."

### Các trường hợp lỗi

| Tình huống                                                                                      | Người dùng thấy                                                                                    |
| ----------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------- |
| Không tải được thư viện Google (mạng, trình chặn)                                               | "Không tải được đăng nhập Google. Bạn vẫn có thể dùng email và mật khẩu."                          |
| Trang web không cấu hình Google                                                                 | Nút Google không hiện                                                                              |
| Máy chủ chưa cấu hình Google, hoặc không liên lạc được Google                                   | "Đăng nhập Google tạm thời không khả dụng"                                                         |
| Giấy xác nhận giả, của ứng dụng khác, quá cũ, bị dùng lại, hoặc email chưa được Google xác minh | "Phiên đăng nhập Google không hợp lệ hoặc đã hết hạn. Vui lòng thử lại."                           |
| Email không phải Gmail hay Google Workspace (khi liên kết hoặc tạo mới)                         | "Tài khoản Google cần dùng Gmail hoặc email Google Workspace. Bạn có thể đăng nhập bằng mật khẩu." |
| Tài khoản nhân sự (không phải thuần Học viên)                                                   | "Tài khoản này cần đăng nhập bằng mật khẩu."                                                       |
| Tài khoản LOCKED, INACTIVE hoặc PENDING_VERIFY                                                  | "Tài khoản không còn hoạt động nên không thể đăng nhập bằng Google."                               |
| Tài khoản đã liên kết với một Google khác                                                       | "Tài khoản đã liên kết với một Google khác"                                                        |
| Bấm liên tiếp                                                                                   | Chỉ xử lý một yêu cầu                                                                              |
| Hai yêu cầu tạo tài khoản cùng lúc                                                              | Hệ thống tự thử lại, không tạo trùng                                                               |

Nhân sự buộc dùng mật khẩu vì tài khoản có nhiều quyền không nên phụ thuộc vào một tài khoản Google bên ngoài.

---

## 6. Duy trì phiên đăng nhập

### Luồng chính

1. Mã của trang web giữ vé vào cửa **trong bộ nhớ**, tải lại trang là mất (xem thêm mục 8).
2. Khi tải lại trang, hiện "Đang khôi phục phiên đăng nhập…" và dùng vé gia hạn trong cookie để xin vé mới.
3. Khi vé vào cửa hết hạn giữa chừng, web tự xin vé mới rồi gửi lại yêu cầu. Người dùng không hề biết.
4. Nhiều yêu cầu cùng hết hạn thì chỉ xin **một lần**, tất cả dùng chung.

> "Mỗi lần gia hạn, vé gia hạn cũ bị hủy và được thay bằng vé mới. Gọi là **xoay vòng**. Nếu một vé đã hủy lại xuất hiện, rất có thể nó đã bị đánh cắp, nên hệ thống hủy luôn cả phiên."

### Các trường hợp

| Tình huống                                              | Hệ thống xử lý                                                  | Người dùng thấy                                       |
| ------------------------------------------------------- | --------------------------------------------------------------- | ----------------------------------------------------- |
| Còn vé gia hạn hợp lệ                                   | Cấp cặp vé mới                                                  | Không gián đoạn                                       |
| Không có vé gia hạn                                     | Từ chối                                                         | Là khách                                              |
| Vé sai, hết hạn 7 ngày, đã đăng xuất                    | Từ chối                                                         | "Phiên đăng nhập đã hết hạn, vui lòng đăng nhập lại." |
| Vé vừa bị xoay được gửi lại trong 10 giây               | Từ chối nhưng **không** hủy phiên (coi là gửi trùng do mạng)    | Yêu cầu đó thất bại                                   |
| Vé đã xoay bị dùng lại sau 10 giây                      | **Hủy toàn bộ phiên**, ghi cảnh báo "dùng lại vé"               | Phải đăng nhập lại                                    |
| Tài khoản không còn ở trạng thái ACTIVE                 | Không cấp vé mới                                                | Bị đăng xuất                                          |
| Quản trị viên bật giới hạn tuổi phiên và phiên quá tuổi | Hủy phiên                                                       | Đăng nhập lại (mặc định không giới hạn)               |
| Hai tab gia hạn đúng cùng lúc                           | Một tab thành công, tab kia bị từ chối nhưng phiên không bị hủy | Tải lại tab đó là vào lại                             |
| Mất mạng khi gia hạn                                    | Không xóa phiên                                                 | "Không kết nối được máy chủ..."                       |
| Mất mạng ngay lúc mở trang                              | Hiển thị như khách                                              | Tải lại khi có mạng                                   |
| Phiên hết hiệu lực khi đang ở trang cần đăng nhập       | Chuyển về đăng nhập, nhớ trang cũ                               | Đăng nhập xong quay lại đúng chỗ                      |

---

## 7. Phân quyền

> "Xác thực trả lời **bạn là ai**. Phân quyền trả lời **bạn được làm gì**."

### Một yêu cầu đi qua các chốt

1. **Trang web:** chưa đăng nhập thì đưa về trang đăng nhập; sai vai trò thì báo "Bạn không có quyền truy cập trang này."
2. **Gateway:** kiểm tra chữ ký, hạn, nguồn phát hành, vai trò hợp lệ, và phiên có bị thu hồi không.
3. **Gateway đổi vé:** thay vé của người dùng bằng một vé nội bộ chỉ sống **60 giây** để gửi vào trong. Thông tin danh tính do trình duyệt tự gắn bị loại bỏ.
4. **Dịch vụ bên trong:** kiểm tra vé nội bộ và vai trò cho từng chức năng.

> "Chặn ở giao diện chỉ để tiện cho người dùng. Chốt thật nằm ở máy chủ, vì ai cũng có thể gọi thẳng vào hệ thống mà không qua giao diện."

### Các trường hợp

| Tình huống                                                                     | Kết quả                                                    |
| ------------------------------------------------------------------------------ | ---------------------------------------------------------- |
| Chức năng công khai (đăng ký, đăng nhập, quên mật khẩu, xác minh, tra từ vựng) | Không cần vé                                               |
| Không có vé, vé giả, vé bị sửa, vé hết hạn                                     | Bị từ chối "chưa xác thực"; web thử gia hạn                |
| Vé thuộc phiên đã thu hồi                                                      | "Phiên đăng nhập đã hết hiệu lực. Vui lòng đăng nhập lại." |
| Có vé hợp lệ nhưng sai vai trò                                                 | "Bạn không có quyền thực hiện thao tác này."               |
| Gọi vào chức năng nội bộ giữa các dịch vụ từ bên ngoài                         | Chặn tuyệt đối                                             |

---

## 8. Đăng xuất và quản lý thiết bị

> "Muốn đăng xuất được thật sự, hệ thống phải quản lý cả hai tấm vé: vé vào cửa (access token, viết tắt AT) và vé gia hạn (refresh token, RT)."

### Hai vé được quản lý thế nào

|                        | Vé vào cửa (AT)                                       | Vé gia hạn (RT)                                                              |
| ---------------------- | ----------------------------------------------------- | ---------------------------------------------------------------------------- |
| Là gì                  | Chuỗi có chữ ký, đọc được người dùng, vai trò, phiên  | Chuỗi ngẫu nhiên, tự nó không mang thông tin                                  |
| Sống bao lâu           | 1 giờ                                                 | 7 ngày, tính lại từ đầu mỗi lần đổi vé mới                                    |
| Trình duyệt giữ ở đâu  | Web giữ trong bộ nhớ                                  | Cookie JavaScript không đọc được, chỉ gửi tới các địa chỉ đăng nhập (`/auth`) |
| Gửi khi nào            | Kèm mọi yêu cầu                                       | Chỉ khi gia hạn hoặc đăng xuất                                                |
| Máy chủ lưu gì         | **Không lưu vé**, chỉ lưu danh sách bị chặn           | Lưu **bản băm** trong database, kèm phiên, thiết bị, địa chỉ mạng, thời gian  |
| Kiểm tra thế nào       | Gateway kiểm chữ ký, hạn và danh sách chặn            | Tra trong database: còn hạn, chưa bị hủy                                      |
| Thu hồi thế nào        | Ghi vào danh sách chặn trong Redis                    | Đánh dấu đã hủy trong database, ghi lý do                                     |

Ngoài ra máy chủ còn đặt vé vào cửa vào một cookie mà JavaScript không đọc được. Cookie này **không được dùng để xác thực**: Gateway chỉ chấp nhận vé gửi kèm trong phần đầu của yêu cầu.

### Phiên là sợi dây nối hai vé

Mỗi lần đăng nhập tạo ra một **phiên** có mã riêng, tương ứng một thiết bị hay trình duyệt. Vé vào cửa ghi mã phiên, mọi vé gia hạn của phiên đó cũng mang cùng mã.

| Thời điểm     | Vé vào cửa | Vé gia hạn                          |
| ------------- | ---------- | ----------------------------------- |
| Đăng nhập     | AT1        | RT1                                 |
| Gia hạn lần 1 | AT2        | RT2, còn RT1 bị đánh dấu "đã xoay"  |
| Gia hạn lần 2 | AT3        | RT3, còn RT2 bị đánh dấu "đã xoay"  |
| Đăng xuất     | Phiên bị chặn | RT3 bị hủy                       |

Tất cả thuộc **cùng một phiên**. Vì vậy trong danh sách thiết bị nó chỉ hiện một dòng, và hủy phiên là hủy được cả hai loại vé. Người dùng nào vào ít nhất một lần trong 7 ngày thì không phải đăng nhập lại (mặc định không giới hạn tuổi phiên).

### Vì sao cần danh sách chặn cho vé vào cửa

> "Vé vào cửa tự chứng minh được bằng chữ ký, máy chủ không cần nhớ nó. Mặt trái là đã phát ra thì không đòi lại được. Nếu chỉ hủy vé gia hạn, người đó vẫn dùng được thêm tối đa 1 giờ. Vì vậy hệ thống có thêm danh sách chặn."

Danh sách chặn có hai kiểu:

- **Chặn một phiên:** dùng khi đăng xuất hoặc đá một thiết bị.
- **Chặn mọi vé của một người được cấp trước một thời điểm:** dùng khi đổi mật khẩu hay bị khóa. Vé cấp sau thời điểm đó vẫn dùng được, nên người dùng đăng nhập lại bình thường.

Mỗi dòng trong danh sách tự xóa sau 61 phút, vì lúc đó vé bị chặn cũng đã tự hết hạn.

### Mỗi hành động tác động lên hai vé ra sao

| Hành động                                       | Vé gia hạn (database)      | Vé vào cửa (danh sách chặn)       |
| ----------------------------------------------- | -------------------------- | --------------------------------- |
| Đăng xuất                                       | Hủy vé của phiên này       | Chặn phiên này                    |
| Đăng xuất một thiết bị                          | Hủy phiên được chọn        | Chặn phiên đó                     |
| Đăng xuất các thiết bị khác                     | Hủy mọi phiên trừ hiện tại | Chặn từng phiên đó                |
| Đổi, đặt lại, tạo mật khẩu                      | Hủy tất cả                 | Chặn mọi vé cấp trước thời điểm đó |
| Quản trị viên khóa, vô hiệu hóa, đổi vai trò    | Hủy tất cả                 | Chặn mọi vé cấp trước thời điểm đó |
| Liên kết Google vào tài khoản chưa xác minh     | Hủy tất cả                 | Chặn mọi vé cấp trước thời điểm đó |
| Xóa tài khoản                                   | Hủy tất cả                 | Chặn mọi vé cấp trước thời điểm đó |
| Phát hiện vé gia hạn cũ bị dùng lại             | Hủy cả phiên               | Chặn phiên đó                     |

### Thiết bị bị đá ra thì biết bằng cách nào

Máy chủ không đẩy thông báo sang thiết bị đó. Nó chỉ phát hiện ở thao tác kế tiếp:

1. Gửi yêu cầu bằng vé vào cửa cũ, Gateway thấy bị chặn và từ chối.
2. Web tự thử gia hạn bằng vé gia hạn, vé này cũng đã bị hủy.
3. Web xóa phiên và yêu cầu đăng nhập lại.

### Đăng xuất

1. Vé gia hạn bị hủy.
2. Phiên được đưa vào danh sách thu hồi, nên vé vào cửa còn hạn cũng **vô hiệu ngay**.
3. Cookie bị xóa, web về trạng thái khách.

### Thiết bị đăng nhập (trong hồ sơ)

Hiển thị trình duyệt, địa chỉ mạng đã che bớt phần cuối, lần hoạt động gần nhất, và đánh dấu "Thiết bị này". Tối đa 50 phiên.

- **Đăng xuất thiết bị:** hủy một phiên cụ thể.
- **Đăng xuất các thiết bị khác:** có hộp xác nhận, giữ lại thiết bị đang dùng.

> "Nếu quên đăng xuất ở máy quán net, người dùng tự đá phiên đó ra từ điện thoại hay máy ở nhà."

### Các trường hợp

| Tình huống                                               | Hệ thống xử lý                                         | Người dùng thấy                                             |
| -------------------------------------------------------- | ------------------------------------------------------ | ----------------------------------------------------------- |
| Đăng xuất khi vé đã hết hạn hoặc không còn               | Vẫn coi là thành công                                  | Về trạng thái khách                                         |
| Mất mạng lúc đăng xuất                                   | Web vẫn xóa phiên cục bộ, nhưng phiên trên máy chủ còn | Tải lại khi có mạng có thể vẫn đăng nhập; nên đăng xuất lại |
| Thu hồi phiên không tồn tại, mã sai, hoặc của người khác | Từ chối "không tìm thấy"                               | Thông báo lỗi                                               |
| Đang tải danh sách                                       |                                                        | "Đang tải danh sách thiết bị…"                              |
| Tải danh sách lỗi                                        |                                                        | "Không tải được danh sách thiết bị. Vui lòng thử lại sau."  |
| Chỉ có một thiết bị                                      |                                                        | Không hiện nút "đăng xuất các thiết bị khác"                |
| Redis lỗi đúng lúc thu hồi                               | Vé gia hạn vẫn bị hủy; vé vào cửa còn dùng được đến khi hết hạn | Thiết bị kia có thể còn dùng tối đa 1 giờ          |
| Tự xóa cookie trên trình duyệt                           | Phiên trên máy chủ vẫn còn                             | Vẫn thấy trong danh sách đến khi hết 7 ngày hoặc bị đá      |
| Thu hồi thành công                                       | Thiết bị kia bị chặn ở yêu cầu kế tiếp                 | "Đã đăng xuất thiết bị."                                    |

---

## 9. Quên mật khẩu và đặt lại mật khẩu

### Bước 1: yêu cầu

1. Nhập email, bấm "Gửi email đặt lại".
2. Màn hình **luôn** báo: "Nếu email tồn tại, hướng dẫn đặt lại mật khẩu sẽ được gửi."
3. Nếu hợp lệ, hệ thống gửi liên kết sống **15 phút**, dùng một lần.
4. Nút gửi lại đếm ngược 60 giây.

| Tình huống                                           | Hệ thống xử lý                                                         |
| ---------------------------------------------------- | ---------------------------------------------------------------------- |
| Email trống hoặc sai định dạng                       | Web báo lỗi dưới ô                                                     |
| Email không tồn tại                                  | Không gửi gì, vẫn báo như thường                                       |
| Tài khoản không ở trạng thái ACTIVE                  | Không gửi gì                                                           |
| Tài khoản tạo bằng Google, chưa từng có mật khẩu     | Gửi email nhắc "hãy đăng nhập bằng Google", tối đa một thư mỗi 15 phút |
| Tài khoản bị xóa mật khẩu do liên kết Google (mục 5) | Vẫn được gửi liên kết để đặt mật khẩu mới                              |
| Yêu cầu lại trong 60 giây                            | Âm thầm bỏ qua                                                         |
| Yêu cầu lại sau 60 giây                              | Liên kết mới, liên kết cũ vô hiệu                                      |
| Mạng lỗi hoặc gửi quá nhanh                          | Hiện thông báo lỗi tương ứng                                           |

### Bước 2: đặt mật khẩu mới

1. Bấm liên kết trong email; mã được đọc rồi xóa khỏi thanh địa chỉ.
2. Nhập mật khẩu mới và xác nhận.
3. Thành công: **đăng xuất mọi thiết bị**, đánh dấu email đã xác minh, gửi email "mật khẩu đã thay đổi", tự chuyển về đăng nhập.

| Tình huống                                           | Người dùng thấy                                                      |
| ---------------------------------------------------- | -------------------------------------------------------------------- |
| Mở trang không có mã trong địa chỉ                   | Hiện thêm ô "Mã đặt lại" để dán mã                                   |
| Mã trống                                             | Lỗi dưới ô                                                           |
| Mã không tồn tại                                     | "Mã token đặt lại mật khẩu không hợp lệ hoặc không tồn tại"          |
| Mã quá 15 phút, đã dùng, hoặc đã bị thay bằng mã mới | "Mã token đã hết hạn hoặc đã được sử dụng"                           |
| Tài khoản rời trạng thái ACTIVE sau khi xin mã       | "Không thể đặt lại mật khẩu cho tài khoản không hoạt động"           |
| Mật khẩu yếu                                         | Lỗi dưới ô; **mã chưa bị tiêu**, sửa mật khẩu và gửi lại được        |
| Hai ô không khớp                                     | "Mật khẩu xác nhận không khớp."                                      |
| Đang đăng nhập mà bấm liên kết đặt lại               | Được đưa về trang chính; cần đăng xuất trước, hoặc dùng Đổi mật khẩu |
| Quản trị viên đã đặt lại mật khẩu trong lúc chờ      | Liên kết cũ vô hiệu                                                  |

> "Vì sao đặt lại xong phải đăng xuất mọi nơi? Vì lý do phổ biến nhất để đặt lại mật khẩu là nghi bị lộ. Đổi khóa mà không mời người lạ ra khỏi nhà thì vô nghĩa."

---

## 10. Đổi mật khẩu

Dành cho người đang đăng nhập. Nhập mật khẩu hiện tại, mật khẩu mới, xác nhận. Có thanh đo độ mạnh để gợi ý.

Thành công thì **mọi phiên bị thu hồi, kể cả phiên hiện tại**, và có email thông báo. Màn hình báo "Đổi mật khẩu thành công!", đến thao tác kế tiếp người dùng được yêu cầu đăng nhập lại.

| Tình huống                               | Người dùng thấy                                                     |
| ---------------------------------------- | ------------------------------------------------------------------- |
| Bỏ trống ô, hai ô không khớp, sai độ dài | Lỗi dưới ô                                                          |
| Email chưa xác minh                      | "Vui lòng xác minh email trước khi thực hiện thao tác này"          |
| Tài khoản chưa có mật khẩu               | Web hiện mục tạo mật khẩu thay cho mục đổi                          |
| Mật khẩu mới yếu                         | Lỗi dưới ô mật khẩu mới                                             |
| Sai mật khẩu hiện tại                    | "Mật khẩu hiện tại không chính xác"                                 |
| Mật khẩu mới trùng mật khẩu cũ           | "Mật khẩu mới phải khác mật khẩu hiện tại"                          |
| Sai 5 lần trong 15 phút                  | "Đã nhập sai mật khẩu quá nhiều lần. Vui lòng thử lại sau 15 phút." |
| Lỗi hệ thống hoặc mạng                   | "Không thể đổi mật khẩu..." hoặc "Đã có lỗi xảy ra..."              |

> "Dù đã đăng nhập vẫn phải nhập mật khẩu cũ, để người mượn máy đang mở sẵn không chiếm được tài khoản."

Bộ đếm 5 lần sai này dùng chung cho đổi mật khẩu, xác thực lại và xóa tài khoản.

---

## 11. Tạo mật khẩu lần đầu cho tài khoản Google

Tài khoản tạo bằng Google chưa có mật khẩu. Muốn thêm cách đăng nhập bằng mật khẩu:

1. Xác nhận lại bằng Google.
2. Nhập mật khẩu mới và xác nhận.
3. Thành công: mọi phiên bị thu hồi, gửi email thông báo, đăng nhập lại.

| Tình huống                                          | Người dùng thấy                                                                           |
| --------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Tài khoản đã có mật khẩu (ví dụ vừa tạo ở tab khác) | "Tài khoản đã có mật khẩu. Hãy dùng chức năng đổi mật khẩu."; web tự chuyển sang form đổi |
| Email chưa xác minh                                 | Yêu cầu xác minh email                                                                    |
| Mật khẩu yếu                                        | Lỗi dưới ô, form giữ nguyên để sửa                                                        |
| Hai ô không khớp                                    | "Mật khẩu xác nhận không khớp."                                                           |
| Xác nhận Google quá 5 phút hoặc đã dùng             | "Vui lòng xác thực lại để thực hiện thao tác này."                                        |
| Chọn nhầm tài khoản Google khác                     | "Tài khoản Google không khớp với tài khoản Google đã liên kết."                           |

---

## 12. Xác thực lại và gỡ liên kết Google

> "Với thao tác nhạy cảm, đã đăng nhập thôi chưa đủ. Hệ thống hỏi lại: có đúng là bạn không?"

**Xác thực lại** bằng mật khẩu hiện tại, hoặc bằng Google nếu không có mật khẩu. Kết quả là một mã sống **5 phút**, dùng **một lần**, chỉ có giá trị cho đúng người và đúng phiên đó.

**Gỡ liên kết:** trong hồ sơ bấm "Gỡ liên kết", xác thực lại, hệ thống gỡ và gửi email thông báo.

| Tình huống                                            | Người dùng thấy                                                                                 |
| ----------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| Không đưa cách xác thực nào, hoặc đưa cả hai          | "Hãy cung cấp đúng một cách xác thực lại."                                                      |
| Sai mật khẩu                                          | Lỗi dưới ô; sai 5 lần thì khóa 15 phút                                                          |
| Google không khớp tài khoản đã liên kết               | "Tài khoản Google không khớp..."                                                                |
| Kho mã tạm thời lỗi                                   | "Xác thực lại tạm thời không khả dụng. Vui lòng thử lại sau."                                   |
| Tài khoản không có mật khẩu và chỉ còn Google         | **Không cho gỡ**: "Không thể hủy liên kết tài khoản OAuth duy nhất khi chưa thiết lập mật khẩu" |
| Chưa hề liên kết                                      | Báo không tìm thấy liên kết                                                                     |
| Gỡ thành công rồi lại bấm đăng nhập Google cùng email | Liên kết được tạo lại, có email báo                                                             |

> "Chặn gỡ cách đăng nhập duy nhất để người dùng không tự khóa mình bên ngoài."

---

## 13. Xóa tài khoản

Có trong hồ sơ và ở một trang công khai riêng (yêu cầu của Google Play).

1. Đọc danh sách hậu quả.
2. Gõ chữ **XÓA**.
3. Nhập mật khẩu, hoặc xác thực Google nếu không có mật khẩu.
4. Xóa ngay, không có thời gian chờ, không hoàn tác.

### Điều gì xảy ra

- Đăng xuất mọi thiết bị.
- Email, họ tên, số điện thoại, mật khẩu bị xóa hoặc ẩn danh; ảnh đại diện bị dọn khỏi kho lưu trữ.
- Các dịch vụ khác nhận tin và dọn dữ liệu học, bài nộp, bản ghi âm, flashcard, thông báo.
- Bài viết cộng đồng giữ lại với tác giả "Người dùng đã xóa".
- Lịch sử giao dịch giữ ở dạng không định danh để đối soát; điểm và gói Premium bị hủy.
- Có thể đăng ký lại cùng email, nhưng là tài khoản hoàn toàn mới.

| Tình huống                                   | Kết quả                                                                  |
| -------------------------------------------- | ------------------------------------------------------------------------ |
| Chưa đăng nhập mở trang xóa                  | Nút "Đăng nhập để xóa tài khoản", đăng nhập xong quay lại                |
| Chưa gõ đúng chữ XÓA                         | Nút xóa bị khóa                                                          |
| Không nhập mật khẩu / không xác thực Google  | Yêu cầu xác nhận                                                         |
| Sai mật khẩu                                 | "Mật khẩu hiện tại không chính xác."; sai 5 lần khóa 15 phút             |
| Google không khớp hoặc không hợp lệ          | Từ chối                                                                  |
| Tài khoản nhân sự                            | "Tài khoản nhân sự không tự xóa được. Vui lòng liên hệ quản trị viên..." |
| Gửi yêu cầu xóa lần nữa cho tài khoản đã xóa | Bỏ qua, không lỗi                                                        |
| Quên mật khẩu mà muốn xóa                    | Trang hướng dẫn dùng Quên mật khẩu trước                                 |
| Xóa xong                                     | Trang "Tài khoản đã được xóa"                                            |

> "Nhân sự không tự xóa được vì họ đang giữ công việc dở dang như bài chờ chấm, nội dung, mã kích hoạt; cần quản trị viên bàn giao."

---

## 14. Quản trị tài khoản

Chỉ quản trị viên. Người khác bị từ chối "Bạn không có quyền thực hiện thao tác này."

| Chức năng                 | Quy tắc và trường hợp ngoại lệ                                                                                     |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| Xem, tìm, lọc người dùng  | Phân trang, lọc theo vai trò, trạng thái, từ khóa                                                                  |
| Tạo tài khoản             | Được chọn vai trò; vẫn kiểm tra trùng email, số điện thoại, độ mạnh mật khẩu. Tài khoản tạo ra chưa xác minh email |
| Sửa họ tên, số điện thoại | Số điện thoại không được trùng người khác                                                                          |
| Đổi trạng thái (khóa, mở) | Chuyển khỏi ACTIVE thì đăng xuất ngay mọi phiên                                                                    |
| Gán vai trò               | Phải có ít nhất một vai trò; đổi xong người đó phải đăng nhập lại                                                  |
| Đặt lại mật khẩu giúp     | Đăng xuất mọi phiên, hủy liên kết đặt lại đang chờ, gửi email cho chủ tài khoản, ghi rõ quản trị viên nào làm      |
| Vô hiệu hóa               | Chuyển sang INACTIVE, không xóa dữ liệu                                                                            |
| Xem lịch sử đăng nhập     | Thấy cả lần thất bại và lý do thật                                                                                 |

### Các chốt an toàn

| Tình huống                                               | Kết quả                                            |
| -------------------------------------------------------- | -------------------------------------------------- |
| Tự khóa hoặc tự vô hiệu hóa chính mình                   | Từ chối                                            |
| Tự gỡ vai trò quản trị của mình                          | Từ chối                                            |
| Khóa, vô hiệu hoặc hạ quyền **quản trị viên cuối cùng**  | Từ chối, hệ thống không bao giờ mất người quản trị |
| Gộp vai trò Quản trị với Tác giả nội dung hoặc Giám khảo | Từ chối (tách nhiệm vụ)                            |
| Đặt lại mật khẩu của chính mình ở đây                    | Từ chối, phải dùng Đổi mật khẩu                    |
| Đặt lại mật khẩu cho tài khoản chỉ dùng Google           | Từ chối                                            |
| Đặt trạng thái DELETED bằng tay                          | Từ chối                                            |
| Sửa tài khoản đã xóa                                     | Từ chối                                            |
| Người dùng không tồn tại                                 | Báo không tìm thấy                                 |

---

## 15. Nhật ký và email thông báo

### Hai loại nhật ký

| Loại              | Ai xem                         | Ghi gì                                                                                                                       | Giữ bao lâu |
| ----------------- | ------------------------------ | ---------------------------------------------------------------------------------------------------------------------------- | ----------- |
| Lịch sử đăng nhập | Quản trị viên                  | Thành công, thất bại và lý do, địa chỉ mạng, trình duyệt                                                                     | 180 ngày    |
| Hoạt động bảo mật | Chủ tài khoản và quản trị viên | Đổi, đặt lại, tạo mật khẩu; liên kết, gỡ Google; thu hồi phiên; đổi vai trò, trạng thái; xác thực lại; phát hiện dùng lại vé | 365 ngày    |

- Đăng nhập vào email không tồn tại thì không ghi.
- Ghi nhật ký thất bại không làm hỏng việc đăng nhập.
- Với việc do quản trị viên làm, chủ tài khoản thấy sự việc nhưng không thấy địa chỉ mạng của quản trị viên.
- Chưa có sự kiện: "Chưa có hoạt động nào." Tải lỗi: "Không tải được hoạt động bảo mật. Vui lòng thử lại sau."

### Email hệ thống gửi

| Email                      | Khi nào                                           |
| -------------------------- | ------------------------------------------------- |
| Xác minh email             | Đăng ký, xin gửi lại                              |
| Đặt lại mật khẩu           | Quên mật khẩu                                     |
| Nhắc đăng nhập bằng Google | Quên mật khẩu trên tài khoản chỉ có Google        |
| Mật khẩu đã thay đổi       | Đổi, đặt lại, tạo mật khẩu, quản trị viên đặt lại |
| Đã liên kết / đã gỡ Google | Khi liên kết thay đổi                             |

> "Email không được gửi trực tiếp trong lúc xử lý. Yêu cầu gửi được ghi cùng lúc với thay đổi dữ liệu rồi chuyển qua hàng đợi. Nếu dịch vụ email tạm hỏng, thao tác vẫn thành công và thư được gửi sau. Nếu thao tác thất bại thì không có thư nào được gửi."

Thư chứa liên kết đã hết hạn sẽ không được gửi nữa, và một sự kiện chỉ gửi một lần.

---

## 16. Sự cố hạ tầng

| Sự cố                                       | Hệ thống xử lý                                             | Lý do                                                 |
| ------------------------------------------- | ---------------------------------------------------------- | ----------------------------------------------------- |
| Redis hỏng khi đăng nhập                    | **Từ chối đăng nhập**: "Đăng nhập tạm thời không khả dụng" | Không đếm được số lần sai thì không mở cửa            |
| Redis hỏng khi người đã đăng nhập đang dùng | Mặc định vẫn cho dùng; có thể cấu hình chặn                | Ưu tiên không làm gián đoạn; vé chỉ sống tối đa 1 giờ |
| Dịch vụ email hỏng                          | Thư chờ trong hàng đợi                                     | Không mất thư                                         |
| Google hỏng                                 | Chỉ đăng nhập Google bị ảnh hưởng                          | Vẫn dùng mật khẩu                                     |
| Mất mạng phía người dùng                    | "Không kết nối được máy chủ..."                            |                                                       |
| Lỗi ngoài dự kiến                           | "Lỗi hệ thống không xác định"                              | Không để lộ chi tiết kỹ thuật                         |

---

## 17. Tổng kết

### Bảy lớp bảo vệ

1. **Mật khẩu:** băm một chiều, có quy tắc độ mạnh; bản băm cũ được tự nâng cấp khi đăng nhập.
2. **Vé:** ngắn hạn, có chữ ký, vé gia hạn xoay vòng và phát hiện dùng lại.
3. **Thu hồi tức thì:** đăng xuất, đổi mật khẩu, khóa tài khoản có hiệu lực ngay.
4. **Chống dò:** đếm số lần sai và giới hạn tần suất.
5. **Không tiết lộ:** thông báo giống nhau khi đăng nhập, quên mật khẩu, gửi lại xác minh.
6. **Xác thực lại** cho thao tác nhạy cảm.
7. **Theo dõi:** nhật ký và email cảnh báo.

### Các mốc thời gian cần nhớ

| Thứ                                     | Thời hạn |
| --------------------------------------- | -------- |
| Vé vào cửa                              | 1 giờ    |
| Vé gia hạn                              | 7 ngày   |
| Vé nội bộ giữa các dịch vụ              | 60 giây  |
| Liên kết xác minh email                 | 60 phút  |
| Liên kết đặt lại mật khẩu               | 15 phút  |
| Mã xác thực lại, mã Google dùng một lần | 5 phút   |
| Chờ giữa hai lần gửi email              | 60 giây  |
| Khóa khi sai mật khẩu nhiều lần         | 15 phút  |

> "Tóm lại, nhóm em không chỉ làm cho người dùng đăng nhập được, mà còn trả lời câu hỏi: **nếu có người cố tình phá thì hệ thống làm gì**. Em xin cảm ơn và sẵn sàng trả lời câu hỏi."

---

## 18. Câu hỏi thường gặp khi bảo vệ

**Vì sao dùng token mà không dùng phiên lưu trên máy chủ?**
Hệ thống có nhiều dịch vụ. Token có chữ ký nên mỗi nơi tự kiểm tra được mà không phải hỏi dịch vụ người dùng mỗi lần.

**Token đã cấp rồi thì thu hồi kiểu gì?**
Gateway giữ danh sách phiên đã thu hồi trong Redis và đối chiếu ở mỗi yêu cầu. Danh sách chỉ cần giữ hơn 1 giờ, vì sau đó vé tự hết hạn.

**Vì sao phải đổi vé ở Gateway?**
Vé bên ngoài và vé bên trong ký bằng hai khóa khác nhau. Lộ vé của người dùng cũng không gọi thẳng được vào dịch vụ bên trong.

**Mất cơ sở dữ liệu thì mật khẩu có lộ không?**
Không lộ nguyên văn: mật khẩu băm bằng BCrypt, các mã và vé gia hạn chỉ lưu bản băm.

**Đăng ký báo "email đã tồn tại" thì có lộ thông tin không?**
Có, đây là đánh đổi để người dùng biết vì sao không đăng ký được. Việc dò hàng loạt bị giới hạn bởi tần suất ở Gateway.

**Kẻ xấu cố nhập sai để khóa tài khoản người khác thì sao?**
Mức chặn chặt (5 lần) gắn với cả email lẫn địa chỉ mạng, nên chủ tài khoản ở nơi khác không bị chặn theo. Khi một email bị sai quá nhiều từ nhiều nơi, hệ thống chỉ bắt chờ vài giây chứ không khóa tài khoản.

**Vì sao web không lưu vé vào localStorage?**
Để mã độc chèn vào trang không đọc được. Web chỉ giữ vé vào cửa trong bộ nhớ; các cookie đều thuộc loại mà mã JavaScript không đọc được.
