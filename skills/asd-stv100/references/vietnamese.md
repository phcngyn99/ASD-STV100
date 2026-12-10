# Quy tắc tiếng Việt kỹ thuật

Các quy tắc VI dưới đây do dự án xây dựng. Đây không phải quy tắc chính thức của ASD hay một tiêu chuẩn quốc gia.
“Bắt buộc” bảo vệ nghĩa. “Khuyến nghị” là cách viết mặc định. “Tùy ngữ cảnh” cho phép chọn cách diễn đạt phù hợp.

| Mã | Mức | Quy tắc và mục đích |
| --- | --- | --- |
| VI1 | Bắt buộc | Giữ dấu tiếng Việt và thuật ngữ chính xác; tránh tạo từ khác nghĩa. |
| VI2 | Khuyến nghị | Nêu chủ thể và đối tượng khi việc lược bỏ gây nhiều cách hiểu. Không bắt mọi câu phải lặp chủ ngữ. |
| VI3 | Bắt buộc | Giữ phủ định, phạm vi lượng từ, điều kiện và quan hệ thời gian. |
| VI4 | Khuyến nghị | Dùng loại từ và đơn vị đếm tự nhiên, đúng đối tượng. |
| VI5 | Khuyến nghị | Dùng xưng hô đã thống nhất; tránh tự suy đoán tuổi, giới hoặc vai vế. |
| VI6 | Bắt buộc | Giữ thuật ngữ nhóm đã định nghĩa; không tự đổi tên hay dịch định danh. |
| VI7 | Khuyến nghị | Tách câu theo ý và quan hệ; không áp một giới hạn số tiếng cứng. |
| VI8 | Tùy ngữ cảnh | Dùng tên tiếng Anh kèm giải thích tiếng Việt một lần khi cách dịch có thể gây nhầm. |

## Trật tự từ và tham chiếu

Tiếng Việt cho phép nêu chủ đề trước rồi mới nói về chủ đề đó. Không cần chuyển mọi câu sang mẫu tiếng Anh.
Tuy vậy, hành động có nhiều chủ thể khả dĩ cần tên rõ ràng.

Mơ hồ: “Gateway gửi cấu hình cho worker sau khi nó khởi động lại.”
Hỏi: “Thành phần nào khởi động lại: gateway hay worker?”
Nếu ngữ cảnh đã xác định worker, viết: “Sau khi worker khởi động lại, gateway gửi cấu hình cho worker.”

Không tự đồng nhất “bên mình”, “hệ thống này”, “bản cũ” hoặc “nó” với một môi trường hay phiên bản cụ thể.
Có thể lược chủ ngữ trong một chuỗi bước khi chủ thể không đổi và người đọc không thể nhầm.

## Phủ định, điều kiện và trạng thái

- “Chưa hoàn tất” không phải “không bao giờ hoàn tất”.
- “Đang gửi” không phải “đã gửi thành công”.
- “Đã chạy” không tự chứng minh “đã chạy thành công”.
- “Chỉ A mới được B” giới hạn chủ thể; “A chỉ được B” giới hạn hành động.
- “Chỉ thực hiện A nếu B” làm B thành điều kiện cần, không phải điều kiện đủ. Với câu mệnh lệnh này, giữ chỉ dẫn gắn với hành động A. Không đổi thành “Nếu B thì thực hiện A” hoặc chỉ viết “Cần có B trước khi thực hiện A”; hai cách này có thể đổi lực của câu. Không suy ra chỉ từ B rằng A được phép hoặc bắt buộc.
- “Không phải mọi bản ghi đều hợp lệ” không có nghĩa là mọi bản ghi đều không hợp lệ.
- “Có thể” có thể nói về khả năng xảy ra, năng lực hoặc sự cho phép. Khi nghĩa này ảnh hưởng hành động, nói rõ nghĩa dự kiến.

Ví dụ trạng thái: “Tác vụ đang chạy. Chưa xác minh bản sao lưu. Chỉ tiếp tục khi đã xác minh bản sao lưu.”
Không rút thành “Tác vụ chạy, bản sao lưu xong, tiếp tục.”

Các từ đã, đang, sẽ, rồi, chưa, mới phụ thuộc ngữ cảnh; không coi chúng là bản dịch một-một của thì tiếng Anh.
Trong “sau khi kiểm tra đạt thì mới mở khóa”, “mới” đánh dấu điều kiện, không chỉ một thời điểm vừa xảy ra.

## Loại từ, số lượng và đơn vị

Viết “ba bản sao”, “hai tệp”, “mỗi máy chủ” theo đối tượng. Không thêm loại từ máy móc.
“Mỗi máy chủ nhận hai bản” khác “hai máy chủ nhận một bản”.
Khi số lượng tổng dễ nhầm, nêu cả số lượng mỗi đối tượng và tổng nếu dữ kiện cho phép tính.
Không đổi dấu phẩy thập phân, dấu chấm, đơn vị hay biểu diễn số trong code hoặc dữ liệu gốc.
Trong lời giải thích, phân biệt rõ “lớn hơn” với “lớn hơn hoặc bằng”; giữ thời gian liên tục khác thời gian cộng dồn.

## Xưng hô

Giữ cách xưng hô mà người dùng chọn khi phù hợp. Không tự gán “anh”, “chị”, “em” dựa trên tên.
Trong mô tả kỹ thuật, tên vai trò như “người vận hành”, “client”, “worker” thường rõ hơn đại từ.
“Bạn” và “tôi” là lựa chọn trung tính trong nhiều trao đổi, không phải quy tắc lịch sự đúng cho mọi tình huống.
Không xóa lịch sự cần thiết để giảm token.

## Thuật ngữ và trao đổi Việt–Anh

Giữ nguyên tên API, tên sản phẩm, tên thuộc tính, error code và thuật ngữ nhóm.
Có thể viết “retry (thử lại)” ở lần đầu nếu người đọc cần; sau đó dùng thống nhất một cách gọi.
“Cache” và “buffer” không tự đồng nghĩa với “bộ nhớ đệm” trong mọi hệ thống. Nếu nhóm phân biệt hai khái niệm, giữ hai tên.
Không đổi toàn bộ câu sang tiếng Anh chỉ vì câu chứa thuật ngữ tiếng Anh.
Trong tài liệu dịch, tôn trọng bảng thuật ngữ của dự án; nêu xung đột thật sự thay vì tự chọn thuật ngữ mới.

## Ví dụ đầy đủ về giới hạn độ dài

Yêu cầu: “Viết trong năm tiếng: Tạm dừng nhập dữ liệu khi nâng cấp. Vẫn cho phép xuất dữ liệu. Chỉ mở lại chức năng nhập sau khi kiểm tra toàn vẹn đạt.”

Trả lời: “Năm tiếng không đủ giữ cả ba yêu cầu. Phương án đầy đủ: Tạm dừng nhập dữ liệu khi nâng cấp. Vẫn cho phép xuất dữ liệu. Chỉ mở lại chức năng nhập sau khi kiểm tra toàn vẹn đạt.”

Nếu trường nhập liệu thực sự chỉ cho năm tiếng, báo xung đột và đề nghị trường dài hơn hoặc liên kết đến hướng dẫn đầy đủ.
Không coi số tiếng, số từ hay số token là phép đo thay thế cho việc người đọc hiểu đúng.

## Lỗi thường gặp

- Dịch từng từ tiếng Anh làm câu tiếng Việt sai quan hệ.
- Tránh cụm từ lặp gây vấp; viết “thông báo lỗi”, không viết “thông báo báo lỗi”.
- Bỏ “chưa” hoặc “mới” để câu ngắn hơn.
- Dùng đại từ lịch sự nhưng không rõ đại từ chỉ ai.
- Dùng “cái” như loại từ chung bắt buộc.
- Đổi thuật ngữ đang dùng thành từ Việt quen hơn nhưng sai khái niệm.
