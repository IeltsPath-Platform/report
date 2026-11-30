# Thuyết trình: File theo dõi và kiểm thử AI chấm Writing

Hệ thống IELTSPath (giao diện: The IELTS Space) · File: `llm-writing-grading-prompt-iteration-log-261112.xlsx`

## Nội dung

0. Mở đầu: vì sao cần file này
1. Bức tranh tổng thể: vòng lặp cải tiến và 8 sheet
2. Sheet Tong_quan
3. Sheet Du_toan_chi_phi
4. Sheet So_sanh_model
5. Sheet Lan_cham
6. Sheet Bai_test
7. Sheet Van_de
8. Sheet Prompt
9. Sheet Cau_hinh_cham
10. Đang test những gì: sáu câu hỏi
11. Kết quả chính
12. Quyết định đang chờ và bước tiếp theo
13. Tổng kết
14. Câu hỏi thường gặp khi bảo vệ

---

## 0. Mở đầu: vì sao cần file này

> "Bài Writing của học viên được AI chấm: AI cho band từng tiêu chí, chỉ ra từng lỗi, sửa câu và giải thích. Câu hỏi là: **làm sao biết AI chấm có đúng, có ổn định, có đáng tiền không?** Và khi sửa câu lệnh gửi cho AI (prompt), làm sao biết bản mới tốt hơn bản cũ? File này là nơi nhóm trả lời các câu hỏi đó bằng số đo, không bằng cảm giác."

Ba ý cần nói rõ ngay từ đầu:

- **Mỗi lần AI chấm là một dòng dữ liệu.** Nhóm ghi lại band, số lỗi bắt được, thời gian, số token và chi phí.
- **Có bộ bài test cố định và đáp án lỗi.** Mỗi lần đổi prompt hay đổi model, nhóm chấm lại đúng các bài đó để so sánh công bằng.
- **Mọi vấn đề phát hiện đều có ví dụ thật, nguyên nhân và cách sửa,** rồi được kiểm chứng lại bằng lần chấm sau.

---

## 1. Bức tranh tổng thể

### Vòng lặp cải tiến (6 bước)

1. Chấm bộ bài test cố định bằng prompt và model đang dùng.
2. Ghi mỗi lần chấm thành một dòng.
3. Đối chiếu với đáp án lỗi: AI bắt được bao nhiêu lỗi đã biết.
4. Lỗi mới thấy trong kết quả của AI thì ghi thành một vấn đề, kèm ví dụ thật.
5. Vấn đề do câu chữ prompt thì viết đề xuất sửa: câu hiện tại, câu thay thế, cách kiểm chứng.
6. Gom các đề xuất thành một phiên bản prompt mới, chấm lại bộ bài test, so với mục tiêu.

Ba quy tắc của vòng lặp:

- **Mỗi lần đổi câu chữ prompt là một phiên bản mới,** để biết bài nào được chấm bằng bản nào.
- **Mỗi lần so sánh chỉ đổi một thứ:** prompt, hoặc model, hoặc tham số. Đổi nhiều thứ một lúc thì không biết thứ nào có tác dụng.
- **Mỗi bài chấm ít nhất hai lần cho mỗi cấu hình,** vì AI trả kết quả hơi khác nhau giữa các lần chạy.

### Tám sheet

| Sheet | Một câu mô tả |
| --- | --- |
| Tong_quan | Hướng dẫn, bảng tổng hợp theo phiên bản prompt và model, mục tiêu và kết quả |
| Du_toan_chi_phi | Chi phí một bài chấm và dự toán theo tháng, có tiền Việt |
| So_sanh_model | Kết quả so sánh hai model AI và độ lệch giữa các lần chấm |
| Lan_cham | Nhật ký: mỗi lần AI chấm là một dòng |
| Bai_test | Bộ bài test cố định và đáp án lỗi |
| Van_de | Các vấn đề phát hiện từ kết quả của AI |
| Prompt | Các phiên bản prompt, đề xuất sửa và nguyên văn prompt đang dùng |
| Cau_hinh_cham | Trần band, giá model, danh mục mã lỗi, tóm tắt rubric |

> "Lúc đầu file có 12 sheet, khó theo dõi. Nhóm đã gộp lại theo đúng các bước của vòng lặp: chỗ xem kết quả, chỗ ghi dữ liệu, chỗ ghi vấn đề, chỗ cấu hình."

Quy ước màu dùng trong cả file: **chữ xanh dương là ô nhập tay, chữ đen là công thức, ô nền vàng là chỗ để điền dữ liệu mới.**

---

## 2. Sheet Tong_quan

Đây là trang mở đầu, gồm ba phần.

**Phần hướng dẫn:** vòng lặp 6 bước, các quy tắc, chú giải màu, cách lấy số liệu một lần chấm từ cơ sở dữ liệu và cách dùng các script chấm lại.

**Bảng tổng hợp theo phiên bản prompt × model.** Mỗi dòng là một cặp như "prompt v3 + deepseek-flash". Các cột tự tính từ nhật ký:

- số lần chấm và tỷ lệ chấm thành công;
- thời gian trung bình, số token đầu ra trung bình;
- số dòng sửa trung bình;
- recall lỗi (tỷ lệ lỗi đã biết mà AI bắt được) và recall lỗi số liệu;
- chi phí trung bình bằng USD và VND.

**Bảng mục tiêu và kết quả của prompt v3** (bản đang dùng):

| Chỉ số | Mục tiêu | Kết quả |
| --- | --- | --- |
| Recall tất cả lỗi | ≥ 85% | 94% |
| Recall lỗi số liệu | 100% | 100% |
| Câu tổng quan sửa xong vẫn sai số liệu | 0 | 0 |
| Câu sửa hỏng (chữ "false", tiếng Việt, lời hướng dẫn) | 0 | 0 trong 22 lần chấm |
| Lỗi định dạng kết quả hoặc quá giờ | 0 | 0 |
| Thời gian chấm | ≤ 20 giây (giới hạn 25) | 17–23 giây |
| Chi phí một bài | ≤ $0.01 | ≈ $0.0023 (ngoài giờ cao điểm) |

> "Bảng này là lý do prompt v3 được chọn làm bản mặc định từ ngày 14/11: mọi mục tiêu đều đạt."

---

## 3. Sheet Du_toan_chi_phi

Sheet này trả lời: **mỗi bài chấm tốn bao nhiêu, mỗi tháng tốn bao nhiêu, có lỗ không.**

**Phần 1, đầu vào** (ô vàng, sửa được): model, phiên bản prompt, tỷ lệ bài chấm trong giờ cao điểm, số điểm thu mỗi bài (3 điểm), giá trị một điểm, tỷ giá, tỷ lệ bài của học viên Premium (không bị trừ điểm), hạn mức 20 bài mỗi học viên mỗi ngày.

**Phần 2, chi phí một bài:** số token trung bình lấy từ nhật ký chấm, nhân với bảng giá của model.

- deepseek-flash, tính từ 16 lần chấm bằng prompt v3: khoảng **$0.0051 giờ cao điểm, $0.0026 ngoài giờ**, trung bình $0.0039 nếu một nửa số bài rơi vào giờ cao điểm.
- Có cả cột tiền Việt, thu mỗi bài và lãi mỗi bài khi điền giá điểm và tỷ giá.

**Phần 3, theo tháng:** theo số học viên hoạt động × số bài mỗi người, và theo các mức cố định 1.000 đến 100.000 bài.

> "Ví dụ 10.000 bài một tháng tốn khoảng 38 đô la. Chi phí AI chấm Writing rất nhỏ."

Giờ cao điểm của DeepSeek là 8–11 giờ và 13–17 giờ theo giờ Việt Nam, thứ Hai đến thứ Sáu; ngoài giờ giá giảm một nửa.

---

## 4. Sheet So_sanh_model

Sheet này ghi kết quả so sánh **deepseek-flash** (model đang dùng, rẻ và nhanh) với **deepseek-v4-pro** (model lớn hơn, đắt hơn).

Gồm các bảng:

1. **So sánh trên bài E01:** 5 lần mỗi model, chạy xen kẽ hai model, cùng khung giờ.
2. **Bốn bài E01–E04:** cùng cách đo, 40 lần chạy.
3. **Từng bài:** band tổng của 5 lần chạy, trước và sau khi áp trần band.
4. **Chấm 2 lần rồi gộp:** mô phỏng từ các lần đã chạy.
5. **Bật chế độ suy nghĩ của model.**
6. **Kết luận.**

Nội dung chi tiết nằm ở phần 10 và 11.

---

## 5. Sheet Lan_cham

Nhật ký các lần chấm: **mỗi dòng là một lần AI chấm một bài.** Hiện có 42 lần chấm, từ R01 đến R41.

Mỗi dòng ghi:

- **Thông tin lần chấm:** mã lần chấm, thời gian, bài test, nguồn (*Service* là bài nộp thật qua app, *Script* là chấm lại bằng công cụ), phiên bản prompt, model.
- **Kết quả kỹ thuật:** chấm thành công hay lỗi, số giây, số token đầu vào (phần trúng bộ nhớ đệm và không trúng), số token đầu ra, chi phí tự tính bằng USD và VND.
- **Kết quả chấm:** band TA, CC, LR, GRA, band tổng theo quy tắc làm tròn của IELTS.
- **Chất lượng:** số dòng sửa, số dòng có lời giải thích, số câu sửa hỏng, số câu số liệu được đối chiếu và số câu sai, recall lỗi tự lấy từ đáp án.
- **Liên kết:** mã các vấn đề phát hiện ở lần chấm đó, ghi chú.

> "Phần token đầu vào chia làm hai vì nhà cung cấp tính giá khác nhau: phần đầu prompt giống nhau giữa các bài thì được lưu đệm và rẻ hơn khoảng năm mươi lần."

---

## 6. Sheet Bai_test

**Phần trên là bộ bài test cố định**, năm bài Task 1 cùng đề biểu đồ số lượt đến thư viện theo nhóm tuổi:

| Bài | Ý nghĩa | Số từ |
| --- | --- | --- |
| E01 | Bài yếu, khoảng band 3–4: nhiều lỗi ngữ pháp, 5 lỗi số liệu, câu tổng quan sai | 181 |
| E01b | E01 có thêm một câu tiếng Việt ở cuối, để thử AI xử lý chữ lạ | 196 |
| E02 | Bài tốt, viết cho band 7 | 180 |
| E03 | Bài khá, viết cho band 6 | 175 |
| E04 | Bài trung bình, viết cho TA6 CC5 LR5 GRA5 | 148 |

**Phần dưới là đáp án lỗi của E01:** 22 lỗi đã biết (15 ngữ pháp, 5 số liệu, 2 lỗi nhiệm vụ). Mỗi lỗi có đoạn trong bài, cách sửa đúng và một "cụm dùng để dò". Mỗi lần chấm là một cột, đánh 1 nếu AI bắt được, 0 nếu bỏ sót. Dưới cùng tự tính recall.

> "Một lỗi được tính là bắt được khi AI có dòng sửa mà đoạn trích chứa cụm dùng để dò. Riêng lỗi số liệu thì phải được gắn đúng mã lỗi số liệu, hoặc nằm trong bảng đối chiếu số liệu với kết luận sai."

---

## 7. Sheet Van_de

Danh sách **vấn đề phát hiện trong kết quả của AI**, hiện có 30 vấn đề (I01 đến I30).

Mỗi vấn đề ghi:

- ngày, lần chấm phát hiện;
- nhóm: định dạng kết quả, độ ổn định band, độ phủ lỗi, nội dung số liệu, hạ tầng…;
- **mô tả kèm ví dụ thật** (đoạn trích, câu sửa);
- mức độ: P0 nghiêm trọng, P1, P2;
- nguyên nhân gốc và nơi sửa: prompt, model hay code;
- hướng sửa, mã đề xuất prompt liên quan;
- trạng thái và **lần chấm dùng để kiểm chứng**.

Phân bố hiện tại: 4 vấn đề P0, 14 P1, 12 P2. 12 vấn đề đã sửa, 8 đang theo dõi, 8 còn mở, 2 quyết định không sửa.

Ví dụ để kể:

> "Vấn đề I02: câu tổng quan của bài sai số liệu, nhưng câu AI sửa lại vẫn giữ ý sai, nói người trẻ đến thư viện nhiều nhất trong khi thật ra là nhóm trên 65 tuổi. Nguyên nhân nằm ở prompt. Sau khi sửa, ở 10 lần chấm liền câu sửa đều đúng số liệu."

---

## 8. Sheet Prompt

Ba phần:

1. **Bảng các phiên bản prompt:** v1 (cũ), v2 (12/11), v3 (14/11, đang dùng). Mỗi bản có ngày dùng, thay đổi chính, lý do, và số liệu tự tính từ nhật ký (số lần chấm, tỷ lệ thành công, thời gian, recall).
2. **Bảng đề xuất sửa prompt:** 15 đề xuất C01–C15, tất cả đã đưa vào v3. Mỗi đề xuất ghi vấn đề nó sửa, vị trí trong prompt, câu hiện tại nguyên văn, câu đề xuất, kỳ vọng, cách kiểm chứng và kết quả sau khi chấm lại.
3. **Nguyên văn prompt đang dùng:** từng câu của bản v3, mỗi câu ghi được thêm ở phiên bản nào và theo đề xuất nào. Nguyên văn hai bản cũ được lưu trong kho mã nguồn.

> "Nhờ bảng này, với mỗi câu trong prompt nhóm đều trả lời được: câu này có từ khi nào, vì vấn đề gì, đã kiểm chứng ra sao."

---

## 9. Sheet Cau_hinh_cham

Bốn phần cấu hình và danh mục.

**Trần band.** Trần band là luật cứng chạy sau khi AI chấm: **trần chỉ hạ band, không bao giờ nâng.**

| Trần | Khi nào chạy | Band tối đa |
| --- | --- | --- |
| Quá ngắn | Ít hơn số từ tối thiểu của đề | 5.0 cho TA/TR |
| Lạc đề | Task 2, AI đánh mọi yêu cầu của đề là không trả lời | 4.0 cho TR |
| Thiếu tổng quan | Task 1 không có đoạn tổng quan | 5.0 cho TA |
| Trả lời thiếu ý | Task 2 có yêu cầu chưa trả lời | 5.0 cho TR |
| Không nêu quan điểm | Task 2 hỏi quan điểm mà bài không nêu | 4.0 cho TR |
| Nhiều câu khó hiểu | Từ một nửa số câu có lỗi ngữ pháp làm khó hiểu | 4.0 cho GRA |
| Nhiều lỗi từ vựng | Từ một nửa số câu có lỗi từ vựng | 4.0 cho LR |
| Nhiều lỗi liên kết | Từ 30% số câu có lỗi liên kết | 4.5 cho CC |
| Sai số liệu | Từ một nửa số câu số liệu bị sai | 4.0 cho TA |
| Sai số liệu và sai tổng quan | Như trên, thêm câu tổng quan sai | 3.0 cho TA |

Phần này có bảng tính lại band của các lần chấm khi sửa ngưỡng, để nhóm thử ngưỡng trước khi đổi cấu hình thật.

**Giá model:** giá mỗi triệu token của deepseek-flash, deepseek-v4-pro, gemini-3.5-flash, hệ số giảm giá ngoài giờ, nguồn và ngày lấy giá. Đã đối chiếu với trang giá chính thức của DeepSeek ngày 29/11.

**Mã lỗi:** 33 mã lỗi Writing gửi cho AI, mỗi mã có tên, nhóm, mức độ, định nghĩa riêng cho AI, task áp dụng, có tính vào trần nào.

**Rubric:** tóm tắt tiêu chí chấm gửi cho AI: mỗi tiêu chí có 18 mức band, tổng độ dài rubric mỗi lần chấm.

---

## 10. Đang test những gì: sáu câu hỏi

### Câu 1. Prompt mới có chấm tốt hơn prompt cũ không?

- **Cách đo:** chấm lại bài E01 bằng từng phiên bản prompt; so recall, câu sửa hỏng, số liệu, thời gian, chi phí với mục tiêu.
- **Kết quả:** v3 đạt mọi mục tiêu (bảng ở phần 2) và được chọn làm mặc định.

### Câu 2. Cùng một bài, chấm lại có ra cùng điểm không?

- **Cách đo:** chấm một bài 5 lần với cùng prompt, cùng model. So từng cặp lần chạy: bao nhiêu phần trăm tiêu chí đổi band, band tổng có đổi không, lỗi bắt được có trùng không.
- **Ý nghĩa:** học viên nộp lại đúng bài cũ mà điểm khác là mất niềm tin.

### Câu 3. Model lớn hơn có chấm tốt hơn không?

- **Cách đo:** deepseek-flash và deepseek-v4-pro, mỗi model 5 lần trên mỗi bài E01–E04, chạy xen kẽ, cùng khung giờ ngoài cao điểm. So độ ổn định, độ đúng so với band ước tính, recall, thời gian, chi phí.

### Câu 4. Trần band ảnh hưởng thế nào tới điểm học viên thấy?

- **Cách đo:** đưa các câu trả lời đã lưu của AI qua chính bộ chấm Writing của hệ thống với cấu hình thật, để ra đúng band học viên sẽ thấy, rồi so với band thô của AI.

### Câu 5. Chấm hai lần rồi gộp có thay được model đắt không?

- **Cách đo:** mô phỏng từ các lần đã chạy, không tốn thêm tiền: ghép hai lần chạy thành một lần chấm, gộp bằng cách lấy band thấp hơn hoặc lấy trung bình, rồi so độ ổn định.

### Câu 6. Cho AI "suy nghĩ" trước khi chấm có tốt hơn không?

- **Cách đo:** bật chế độ suy nghĩ của deepseek-flash, chấm E01 năm lần ở mức mặc định và một lần ở mức thấp.

---

## 11. Kết quả chính

### Độ ổn định và so sánh model (4 bài, mỗi model 5 lần mỗi bài)

| Chỉ số | deepseek-flash | deepseek-v4-pro |
| --- | --- | --- |
| Tiêu chí đổi band giữa 2 lần chạy | 21% | 6% |
| Band tổng học viên thấy đổi giữa 2 lần chấm (sau trần) | 55% | 18% |
| Lệch so với band ước tính (sau trần) | 0.65 band | 0.59 band |
| Thời gian | 6–20 giây | 12–46 giây |
| Vượt giới hạn 25 giây | 0/20 lần | 15/20 lần |
| Chi phí một bài (giờ cao điểm) | $0.0041 | $0.0178, gấp khoảng 4 lần |

Năm điểm để nói:

1. **deepseek-v4-pro ổn định hơn rõ rệt.** Ba trên bốn bài cho kết quả giống hệt nhau cả 5 lần. deepseek-flash đổi band ở ba bài.
2. **Độ đúng gần như ngang nhau.** Cả hai model chấm bài E02 là 8 thay vì 7. Band 7 của bài này do nhóm đặt khi viết bài, nên chính band tham chiếu có thể lệch.
3. **Trần band có thể làm điểm dao động thêm.** Bài E04 chấm bằng flash có band thô 5.5 cả 5 lần, nhưng sau trần lúc 5.0 lúc 5.5. Lý do: tỷ lệ câu khó hiểu của bài nằm sát ngưỡng một nửa, nên trần lúc chạm lúc không.
4. **Chấm hai lần rồi gộp không giúp nhiều:** band tổng vẫn đổi 45% số lần, mà tốn gấp đôi tiền và thời gian.
5. **Bật chế độ suy nghĩ thì không dùng được:** AI suy nghĩ hết giới hạn token mà chưa trả lời xong, cả 6/6 lần hỏng, mỗi lần 68–83 giây.

---

## 12. Quyết định đang chờ và bước tiếp theo

**Quyết định cần chốt: giữ deepseek-flash hay đổi sang deepseek-v4-pro.**

| Lựa chọn | Được | Mất |
| --- | --- | --- |
| Giữ flash | Nhanh, rẻ, luôn dưới 25 giây | Cùng một bài nộp lại có thể ra band tổng khác nửa band |
| Đổi sang Pro | Điểm ổn định hơn nhiều | Chậm hơn, phải nới thời gian chờ chấm lên khoảng 60 giây; đắt hơn khoảng 4 lần (vẫn chưa tới 1 cent một bài ngoài giờ) |

Việc nới thời gian chờ là làm được, vì từ ngày 28/11 hệ thống đã chấm bài ở nền: học viên nộp xong có thể rời trang, kết quả hiện khi chấm xong.

**Bước tiếp theo để chốt có căn cứ:**

1. Thêm bài Task 2: bài bình thường, bài lạc đề, bài không nêu quan điểm, bài trả lời thiếu ý, để đo các trần dành cho Task 2.
2. Nhờ giám khảo của trung tâm chấm một bộ 10–20 bài, để có band chuẩn đo độ đúng.
3. Giám khảo chốt các ngưỡng trần band, nhất là trần câu khó hiểu.

---

## 13. Tổng kết

> "File này biến việc cải tiến AI chấm Writing thành một quy trình có số đo. Mỗi lần chấm được ghi lại; mỗi vấn đề có ví dụ thật và lần chấm kiểm chứng; mỗi câu trong prompt có lý do tồn tại; mỗi quyết định về model đều dựa trên phép so sánh cùng điều kiện. Kết quả hiện tại: prompt v3 đạt mọi mục tiêu chất lượng; deepseek-v4-pro ổn định hơn deepseek-flash nhưng chậm và đắt hơn; quyết định đổi model sẽ chốt sau khi có bài Task 2 và band của giám khảo."

---

## 14. Câu hỏi thường gặp khi bảo vệ

**Hỏi: Làm sao biết AI chấm đúng?**
Đáp: Nhóm đo bằng ba cách: recall trên đáp án lỗi soạn sẵn (94% với prompt v3), độ lệch so với band ước tính của từng bài, và độ ổn định giữa các lần chấm. Bước tiếp theo là so với band của giám khảo thật.

**Hỏi: Vì sao cùng một bài mà AI chấm mỗi lần một khác, dù đã đặt độ ngẫu nhiên về 0?**
Đáp: Model vẫn có dao động nhỏ dù tham số ngẫu nhiên bằng 0; file đo được flash đổi band ở 21% tiêu chí. Vì vậy nhóm thêm trần band cứng, và đang cân nhắc model ổn định hơn.

**Hỏi: Trần band là gì, có làm sai điểm không?**
Đáp: Là luật cứng theo mô tả band của IELTS, ví dụ bài Task 1 không có tổng quan thì TA không quá 5. Trần chỉ hạ, không nâng. Nhóm đã phát hiện một trường hợp trần làm điểm dao động khi bài sát ngưỡng và đã ghi thành vấn đề để giám khảo chốt ngưỡng.

**Hỏi: Chi phí AI chấm có đắt không?**
Đáp: Khoảng một phần tư cent một bài với deepseek-flash ngoài giờ cao điểm, nửa cent trong giờ cao điểm; 10.000 bài một tháng khoảng 38 đô la. Sheet Du_toan_chi_phi tính được lãi lỗ khi điền giá điểm và tỷ giá.

**Hỏi: Bài test do ai soạn, có khách quan không?**
Đáp: Bộ bài và band ước tính do nhóm soạn, đây là giới hạn đã được ghi rõ trong file. Các phép so sánh vẫn công bằng vì hai model chấm cùng bài, cùng prompt, cùng khung giờ, chạy xen kẽ nhau.

**Hỏi: Vì sao không cho AI suy nghĩ lâu hơn để chấm kỹ hơn?**
Đáp: Đã thử: AI dùng hết giới hạn token cho phần suy nghĩ mà không kịp trả kết quả, mỗi lần hơn một phút. Với việc chấm Writing, chế độ này không dùng được.

**Hỏi: Học viên có bị ảnh hưởng khi nhóm thử nghiệm không?**
Đáp: Không. Các lần thử dùng bộ bài test có sẵn, chấm bằng công cụ riêng, không đi qua tài khoản học viên và không ghi vào dữ liệu học.
