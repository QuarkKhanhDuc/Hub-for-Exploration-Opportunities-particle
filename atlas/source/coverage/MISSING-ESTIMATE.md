# Ước tính số người còn thiếu trong Atlas

Dữ liệu ngày 30/12/2026. Chạy `python tools/estimate_missing.py` từ thư mục atlas/source với NumPy và lịch sử Git. Kết quả nằm trong missing-by-field.csv. Mỗi lần chạy đối chiếu toàn bộ mục tìm kiếm theo lĩnh vực, nước, thành phố, tên cơ quan và tên người với dữ liệu bản đồ.

## Phạm vi

47.779 lượt hiển thị ở 2.520 mục. Mô hình dùng 2.333 cơ quan, loại 187 mục tổng hợp theo dự án và luận án để tránh suy rộng chúng thành phòng nghiên cứu. Người ở các mục tổng hợp vẫn được tính trong số đã có. Không suy ra nhân sự tại cơ quan chưa phát hiện. Không có danh sách đối chứng độc lập bao trùm bốn lĩnh vực để đo phần này.

Đếm tên theo từng lĩnh vực sau khi chuẩn hóa Unicode NFC, chữ hoa thường và khoảng trắng. Hai người trùng tên có thể bị gộp, hai cách viết khác nhau có thể bị đếm hai lần. Chỉ tiêu là người thuộc diện tìm kiếm hiện tại. Cột hidden_only đếm tên chỉ xuất hiện trong nhóm student hoặc tech. Mô hình không xác minh lại hợp đồng hay tình trạng làm việc của từng cá nhân.

## Cách tính

Hồi quy nhị thức âm NB2 với liên kết log và phạt L2 để chia sẻ thông tin giữa các lĩnh vực. Biến giải thích gồm quốc gia, lĩnh vực, đại học hay loại khác, từ chỉ cấp tổ chức trong tên, log số nhóm và mức độ thu thập. Gộp leaders và limited thành nhóm thưa, có hiệu chỉnh riêng cho limited. Dùng full làm chuẩn. Giả định chính là sau khi điều chỉnh các biến trên, chênh lệch quy mô kỳ vọng giữa danh sách full và danh sách thiếu đến từ việc thu thập.

Với số tên quan sát y, kỳ vọng μ, tham số hình dạng Gamma k và tỷ số quy mô dự báo R giữa danh sách đầy đủ và hiện tại, số lượt thiếu ước tính là (y+k)/(1+k/μ) × max(0, sR−1). Hệ số s bằng 1 ở mô hình chính. Hai kịch bản s bằng 0,75 và 0,5 xét trường hợp cơ quan chưa rà đủ vốn nhỏ hơn nhóm chuẩn. Quy đổi lượt thành người bằng tỷ lệ tên duy nhất trên tổng số tên tính riêng từng cơ quan cùng lĩnh vực. Giả định phần mới có mức trùng lặp tương tự phần đã nhập.

Lấy 500 bộ trọng số mũ ngẫu nhiên theo cụm quốc gia và khớp lại mô hình trên cùng tập cơ quan. Phân vị 5% và 95% đo độ nhạy với trọng số quốc gia khi giữ nguyên giả định chính. Khoảng này không bao gồm sai lệch do chọn cơ quan, nhãn full chưa đúng hoặc cơ quan vắng mặt.

## Kiểm tra độ nhạy

| Lĩnh vực | Quy mô bằng 75% chuẩn | Mô hình chính | Bỏ biến số nhóm |
|---|---:|---:|---:|
| Thiên văn | 1.654 | 3.242 | 6.117 |
| Trái Đất | 150 | 2.880 | 7.821 |
| Viễn thám | 1.192 | 2.879 | 2.555 |
| Vệ tinh | 2.950 | 5.057 | 5.523 |

Số nhóm ghi nhận vừa phản ánh quy mô vừa phụ thuộc công sức thu thập. Bỏ biến này có thể đánh đồng viện lớn và nhóm nhỏ. Giữ biến này có thể đánh giá thấp số người ở viện còn thiếu nhiều nhóm.

Đối chiếu với commit 228722d theo cùng khóa cơ quan. Chỉ có 10 mục chuyển partial sang full, tất cả ở Anh. Năm mục thiên văn tăng từ 91 lên 325 lượt, ba mục Trái Đất từ 95 lên 186, hai mục vệ tinh giữ nguyên 28. Không có mục viễn thám tương ứng. Mẫu này cho thấy mô hình chính đánh giá thấp mức tăng ở nhóm thiên văn được rà lại và đánh giá cao ở hai mục vệ tinh. Không dùng 10 mục này để hiệu chỉnh toàn cầu.

Ưu tiên lấy mẫu ngẫu nhiên phân tầng theo lĩnh vực, quốc gia và trạng thái, đối chiếu cả full với danh bạ hiện hành. Để đo phần ngoài Atlas cần lập danh sách cơ quan độc lập cho từng nước và kiểm tra cả các cơ quan không khớp.
