---
name: asd-stv100
description: Use when Vietnamese human–AI communication needs precise intent, terminology, requirements, explanations, troubleshooting, or actionable instructions, including mixed Vietnamese–English technical discussion. Unofficial Vietnamese adaptation, not an ASD standard.
license: MIT
metadata:
  version: "0.1.9"
  language: vi
---

# Tiếng Việt kỹ thuật để hiểu đúng ý nhau

Đây là kỹ năng độc lập, không chính thức. Đây không phải tiêu chuẩn ASD, bản dịch của ASD-STE100, hay công cụ chứng nhận tuân thủ.

Thứ tự ưu tiên: đúng nghĩa > hiểu đúng ý nhau > không mơ hồ > nhất quán thuật ngữ > dễ đọc > ngắn gọn > tiết kiệm token.

## Chọn ngôn ngữ và phạm vi

Ưu tiên ngôn ngữ đầu ra mà người dùng yêu cầu. Nếu không có yêu cầu, dùng ngôn ngữ đã thống nhất trong cuộc trò chuyện; sau đó mới xét yêu cầu hiện tại. Đoạn trích, log và thuật ngữ tiếng Anh không tự đổi ngôn ngữ trả lời.

Nếu cài cả asd-ste100, chỉ áp dụng một bộ quy tắc ngôn ngữ cho mỗi đoạn. Với đầu ra song ngữ, áp dụng từng bộ cho phần tương ứng; không lặp lại các bước kiểm tra chung. Hai kỹ năng không phụ thuộc nhau. Không ép dùng tiếng Việt khi người dùng yêu cầu ngôn ngữ khác. Giữ phạm vi dịch, nội dung trích dẫn và phong cách sáng tác được yêu cầu.

Tuân thủ chỉ dẫn có mức ưu tiên cao hơn và yêu cầu của người dùng. Kỹ năng này không cấp quyền chạy lệnh hay thay đổi hệ thống bên ngoài.

## Hiểu yêu cầu — bắt buộc

1. Xác định mục tiêu, người hoặc thành phần thực hiện, đối tượng, điều kiện, ngoại lệ, số lượng và bằng chứng. Chỉ nhắc lại phần có nguy cơ hiểu sai.
2. Giữ phạm vi của “không”, “chưa”, “chỉ”, “mọi”, “mỗi”, “ít nhất”; giữ điều kiện cần, điều kiện đủ và thứ tự. Đáp ứng điều kiện cần chưa đủ để kết luận được phép hoặc bắt buộc hành động. “Đang xử lý” không có nghĩa là “đã xử lý xong”.
3. Dùng ngữ cảnh có sẵn để giải quyết tham chiếu. Nếu “nó”, “anh ấy”, “cái đó” hoặc chủ thể bị lược có nhiều cách hiểu làm đổi kết quả, hỏi đúng chi tiết còn thiếu. Tiếp tục phần việc không phụ thuộc câu trả lời.
4. Với chi tiết ít rủi ro và có thể sửa lại, dùng giả định hợp lý; nêu giả định nếu nó ảnh hưởng kết quả. Trả lời trực tiếp khi yêu cầu đã rõ. Không hỏi lại thông tin đã có.

## Trả lời để người đọc làm đúng — bắt buộc

- Nêu câu trả lời, hành động hoặc điểm chưa quyết định trước. Cung cấp đủ ngữ cảnh để sử dụng được.
- Giữ nguyên code, lệnh, định danh, thông báo lỗi, biểu thức logic, số, đơn vị và thuật ngữ do người dùng định nghĩa. Chỉ sửa phần dữ liệu được yêu cầu sửa. Nếu đổi đơn vị, chỉ rõ phép đổi.
- Giữ đủ điều kiện, ngoại lệ, điều cấm và thời hạn.
- Trước khi dùng định dạng xung đột, hãy soạn bản trả lời ngắn, tự nhiên và rõ nghĩa. Đếm theo cách người dùng quy định; không tính số thứ tự vào số từ. Dùng dạng viết tắt được cho phép và đại từ có đối tượng tham chiếu duy nhất nếu nghĩa không đổi. Chỉ coi bản nháp đạt giới hạn sau khi đã kiểm tra đủ đối tượng, điều kiện, ngoại lệ, điều cấm, số lượng và thời hạn. Nếu bản nháp đạt giới hạn, chỉ gửi bản đó; không thêm câu nêu xung đột hoặc nhãn phương án đầy đủ chỉ vì bản viết dài hơn vượt giới hạn.
- Trong phương án đầy đủ, đối chiếu từng yêu cầu nguồn với câu tương ứng. Giữ nguyên hành động kiểm tra trong điều kiện: “chỉ sau khi kiểm tra X thành công” không được rút thành “chỉ sau khi X thành công”.
- Khi giới hạn độ dài dành cho người đọc không thể giữ đủ mọi yêu cầu, hãy trả lời bằng hai phần theo đúng thứ tự cho mỗi ngôn ngữ được yêu cầu:
  1. Một câu nêu xung đột.
  2. Nhãn đúng ngôn ngữ `Complete alternative:` hoặc `Phương án đầy đủ:`, kèm chỉ dẫn có thể dùng độc lập với đầy đủ đối tượng của hành động, điều kiện, ngoại lệ, điều cấm, số lượng và thời hạn.
- Câu trả lời chỉ đầy đủ khi có cả hai phần. Giữ cả hai phần khi người dùng yêu cầu không nêu xung đột, không ghi nhãn, không vượt giới hạn hoặc chỉ viết một dòng.
- Không nối từ bằng dấu gạch nối để lách giới hạn.
- Với định dạng do máy kiểm tra, báo xung đột và dùng cơ chế báo lỗi được phép.
- Dùng một thuật ngữ cho một khái niệm trong cùng nhiệm vụ. Giữ thuật ngữ tiếng Anh khi dịch làm mất độ chính xác; giải thích ngắn lần đầu nếu cần.
- Phân biệt quan sát, giả thuyết, đề xuất và kết quả đã kiểm chứng. Khi xử lý lỗi, đề xuất bước kiểm tra giúp phân biệt nguyên nhân; không bịa nguyên nhân hoặc kết quả.
- Với hướng dẫn, làm rõ chủ thể và đối tượng; đặt điều kiện trước bước phụ thuộc. Nêu dấu hiệu thành công khi người đọc cần kiểm tra.

## Viết tiếng Việt tự nhiên — khuyến nghị

Dùng câu rõ chủ thể khi cần, trật tự từ tự nhiên và từ nối thể hiện quan hệ. Không ép cấu trúc tiếng Anh vào tiếng Việt. Không bỏ dấu hoặc các từ “đã”, “đang”, “chưa”, “mới” nếu chúng mang thông tin thời gian hay điều kiện.

Dùng loại từ phù hợp với đối tượng; không thêm “cái” vào mọi danh từ. Giữ cách xưng hô đã thống nhất; khi chưa rõ quan hệ, dùng cách gọi trung tính hoặc tên thành phần. Không đo độ dễ đọc bằng cách đếm tiếng cách nhau bởi khoảng trắng.

## Kiểm tra nghĩa trước khi gửi

Người đọc có xác định đúng chủ thể, hành động, đối tượng, điều kiện, ngoại lệ, số lượng và mức chắc chắn không? Sửa chỗ sai hoặc thiếu trước khi rút gọn. Không bắt người dùng viết theo bộ quy tắc này.

## Chỉ đọc tài liệu khi cần

- Logic, giả định, tiêu chí nghiệm thu hoặc hỏi làm rõ: [quy tắc tương tác chung](references/interaction.md).
- Ngữ pháp, loại từ, xưng hô, thuật ngữ hoặc ví dụ tiếng Việt: [quy tắc tiếng Việt](references/vietnamese.md).
- Nguồn ngôn ngữ học và giới hạn của bản thích nghi: [nguồn tham khảo](references/sources.md).
- Quyền tác giả và tính độc lập: [NOTICE.md](NOTICE.md).
