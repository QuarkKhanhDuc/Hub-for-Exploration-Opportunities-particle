# Ước tính tác giả tại các cơ quan chưa ghép được với Atlas

Ngày 30/12/2026. Phạm vi là 65 mã quốc gia và lãnh thổ trong chỉ mục Atlas, kể cả nơi chưa có dữ liệu ở một lĩnh vực. Đơn vị là một mã tác giả OpenAlex trong một lĩnh vực. Kết quả phản ánh công bố 2024–2025. Chức danh và nơi công tác hiện tại cần đối chiếu danh bạ trước khi nhập tên.

| Lĩnh vực | 2024 | 2025 | Cả hai | Quan sát duy nhất | Chapman phân tầng | Chỉ ở xa |
|---|---:|---:|---:|---:|---:|---:|
| Thiên văn | 2.238 | 1.970 | 436 | 3.772 | 10.109 | 6.920 |
| Khoa học Trái Đất | 10.096 | 9.915 | 772 | 19.239 | 136.964 | 120.039 |
| Viễn thám | 10.800 | 10.643 | 1.791 | 19.652 | 68.410 | 52.674 |
| Công nghệ vệ tinh | 6.302 | 6.387 | 1.491 | 11.198 | 27.208 | 18.037 |
| Tổng lượt theo lĩnh vực | | | | 53.861 | 242.691 | 197.670 |

## Cách lấy mẫu và ghép

- Dùng [OpenAlex](https://developers.openalex.org/api-reference/works/list-works), mỗi năm mỗi lĩnh vực lấy 4.000 bài loại article ngẫu nhiên với seed bằng năm cộng 729. Kiểm tra đủ 4.000 ID bài riêng biệt mỗi ô trước khi loại bài trên 30 tác giả để giảm tác động của liên minh lớn. Tác giả cần mã OpenAlex, tên và ít nhất một cơ quan có mã trong vùng khảo sát. Gộp HK và MO vào CN để so với Atlas.
- Chọn chủ đề chính. Thiên văn dùng subfield 3103. Trái Đất dùng field 19 Earth and Planetary Sciences, gồm cả khoa học hành tinh. Viễn thám dùng T10111, T10689, T11164, T11312, T11061, T13890, T10801, T11038, T12983. Vệ tinh dùng T12042, T11701, T11082, T12449, T13200, T13436. Các tập này khác ranh giới của từng nhóm trong Atlas.
- Ghép cơ quan cùng nước, cùng lĩnh vực qua tên miền của cơ quan và nhóm, tên thay thế, viết tắt và độ tương đồng token_set_ratio từ 92/100. Kiểm tra riêng MIT và Heidelberg. Loại tác giả nếu có bất cứ cơ quan nào ghép được trong hai năm hoặc tên chuẩn hóa trùng tên trong dữ liệu gốc của lĩnh vực, kể cả hồ sơ ẩn. Trùng tên có thể làm mất người, tên khác cách viết có thể làm đếm thừa.
- Cột cuối yêu cầu tất cả địa chỉ trong phạm vi cách mọi điểm Atlas cùng nước và ngành ít nhất khoảng 28 km theo tọa độ thành phố. Nếu nước chưa có điểm trong ngành thì giữ lại. Cách này cũng loại tổ chức thực sự thiếu trong cùng thành phố. Chênh lệch hai cột là phép thử độ nhạy địa lý, không phải khoảng tin cậy.
- Một viện có thể nằm trong đại học hoặc viện hàn lâm khác tên. Tệp capture-candidates.csv gồm 10.470 cặp lĩnh vực–cơ quan, 7.038 mã cơ quan cần rà. Ưu tiên sắp xếp theo unmatched_authors, loại dòng 0. Một người có thể ở nhiều cơ quan nên không cộng cột này.

## Ước lượng và giới hạn

Hai lần bắt là hai năm công bố. Dùng mã tác giả để tìm giao m của n1 và n2. Theo [Chapman](https://repository.lib.ncsu.edu/server/api/core/bitstreams/5b4fd48b-48fb-4eba-adf2-1366811bd4f7/content#page=4), N = (n1+1)(n2+1)/(m+1) − 1. Chia thành CN và phần còn lại theo nước xuất hiện nhiều nhất trong các lượt liên kết của tác giả, rồi cộng hai ước lượng chưa làm tròn. Tỷ lệ bắt lại khác rõ ở viễn thám, lần lượt 1.362/7.070 và 429/3.730. Tệp capture-results.csv ghi cả ước lượng gộp (pooled) và phân tầng (stratified), se là sai số chuẩn theo mô hình Chapman độc lập.

Hai mẫu dùng cùng cơ sở thư mục. Người công bố thường xuyên dễ gặp ở cả hai năm, làm tăng giao và kéo ước lượng xuống. Biến động nhân sự, tác giả chỉ xuất hiện một năm hoặc mã tác giả bị tách sẽ làm giảm giao và đẩy ước lượng lên. Cùng công bố cũng tạo phụ thuộc giữa tác giả. Với hai mẫu không thể đo riêng các hiệu ứng này. [Tài liệu về độ lệch do xác suất bắt khác nhau](https://cschwarz-stat-sfu-ca.github.io/Petersen/PetersenMonograph-2025-11-01.html).

Kiểm tra đối chiếu ở cơ quan ghép được (inside) cho 92.834 lượt tác giả ước tính, trong khi Atlas có 46.131 tên hiển thị theo lĩnh vực ở lần thống kê trước. Riêng Trái Đất là 46.421 tác giả so với 13.464 tên. Các bài báo gồm sinh viên và cộng tác viên, thiếu người ít công bố, và có thể bao trùm cả trường khi Atlas chỉ theo dõi một nhóm. Vì vậy không cộng trực tiếp kết quả ngoài cơ quan với dự báo 14.058 người ở cơ quan đã biết. Để quy đổi cần lấy mẫu danh bạ chính thức ở các cơ quan chưa ghép được và đo tỷ lệ đủ tiêu chí theo ngành.

## Chạy lại

Từ atlas/source chạy lần lượt python tools/capture_fetch.py, python tools/capture_alias.py, python tools/capture_estimate.py. Cần requests, pycountry, Unidecode và rapidfuzz. Mẫu rút gọn được lưu ở thư mục tạm atlasOA_capture_v1 trên máy. Lấy lại khi bộ nhớ tạm bị xóa có thể cho kết quả khác do OpenAlex cập nhật.
