# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

| Bộ | Dữ liệu (buyers, min_orders) | Kết quả đúng | Kết quả của mã AI | Đúng / Sai | Sau khi sửa (hàm 1 / hàm 2) |
|---|---|---|---|---|---|
| 1 | (["KH01", "KH01"], 2) | ["KH01"] | [] | Sai | ["KH01"] / ["KH01"] |
| 2 | (["kh01 ", "KH01", " kh01"], 2) | ["KH01"] | [] | Sai | ["KH01"] / ["KH01"] |
| 3 | ([" kh02 ", " kh02 ", " kh02 "], 2) | ["KH02"] | [" kh02 "] | Sai | ["KH02"] / ["KH02"] |
| 4 | (["KH09", "KH02", "KH09", "KH02", "KH09", "KH02"], 2) | ["KH02", "KH09"] | ["KH09", "KH02"] | Sai | ["KH02", "KH09"] / ["KH02", "KH09"] |
| 5 | (["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2) | ["KH01", "KH03"] | [] | Sai | ["KH01", "KH03"] / ["KH01", "KH03"] |
| 6 | (["KH01", "KH02", "KH01", "KH03", "KH01"], 2) | ["KH01"] | ["KH01"] | Đúng | ["KH01"] / ["KH01"] |

## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu làm lộ lỗi | Dòng lệnh gây lỗi | Nguyên nhân |
|---|---|---|---|
| 1 | (["KH01", "KH01"], 2) | if buyers.count(b) > min_orders and b not in result: | Dùng dấu > thay vì >= nên khách có đúng min_orders đơn bị bỏ sót |
| 2 | (["kh01 ", "KH01", " kh01"], 2) | for b in buyers: và buyers.count(b) | Không chuẩn hóa (.strip().upper()) nên cùng 1 khách bị coi là khác nhau và giữ nguyên chữ thường/khoảng trắng |
| 3 | (["KH09", "KH02", "KH09", "KH02", "KH09", "KH02"], 2) | return result | Thêm vào result theo thứ tự xuất hiện rồi trả về luôn, không sắp xếp tăng dần theo mã |

### Chạy tay lỗi 1
Bộ dữ liệu: buyers = ["KH01", "KH01"], min_orders = 2.
Lượt 1: b = "KH01", buyers.count("KH01") = 2. Kiểm tra 2 > 2 sai nên bỏ qua, result = [].
Lượt 2: b = "KH01", buyers.count("KH01") = 2. Kiểm tra 2 > 2 sai nên bỏ qua, result = [].
Kết thúc trả về [] thay vì ["KH01"].

### Chạy tay lỗi 2
Bộ dữ liệu: buyers = ["kh01 ", "KH01", " kh01"], min_orders = 2.
Lượt 1: b = "kh01 ", buyers.count("kh01 ") = 1, không > 2 nên bỏ qua.
Lượt 2: b = "KH01", buyers.count("KH01") = 1, không > 2 nên bỏ qua.
Lượt 3: b = " kh01", buyers.count(" kh01") = 1, không > 2 nên bỏ qua.
Kết thúc trả về [] thay vì ["KH01"].

### Chạy tay lỗi 3
Bộ dữ liệu: buyers = ["KH09", "KH02", "KH09", "KH02", "KH09", "KH02"], min_orders = 2.
Lượt 1: b = "KH09", count = 3 > 2 và chưa có trong result -> result = ["KH09"].
Lượt 2: b = "KH02", count = 3 > 2 và chưa có trong result -> result = ["KH09", "KH02"].
Các lượt 3 đến 6: các mã đều đã có trong result nên bỏ qua.
Kết thúc trả về ["KH09", "KH02"] thay vì ["KH02", "KH09"].

## 3. Độ phức tạp thật của mã AI

Số lần so sánh của count() với n đơn của n khách khác nhau: n * n = n^2 lần (mỗi phần tử trong n phần tử đều gọi count() duyệt lại toàn bộ n phần tử của list).

Số lần so sánh của `in result`: Với n khách khác nhau và min_orders >= 1 thì điều kiện count() > min_orders sai ngay nên in result chạy 0 lần; còn nếu xét trường hợp cả n khách đều đủ ngưỡng để vào result thì result dài dần từ 0 đến n - 1, tổng số lần so sánh là 0 + 1 + ... + (n - 1) = n(n - 1) / 2 lần.

Big-O thời gian: O(n^2) ; bộ nhớ phụ: O(n) (vì result có thể chứa tới n / min_orders mã khách, tăng theo n chứ không cố định O(1)).

Thời gian đo với 50.000 đơn: 90.02 giây (Python 3.15.2, máy Intel Core i7-12650H)

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI | Quyết định (giữ / sửa / loại bỏ) | Lý do |
|---|---|---|
| Vòng lặp `for b in buyers` | Sửa | Đổi sang duyệt trên list đã chuẩn hóa .strip().upper() và không làm thay đổi list gốc |
| `buyers.count(b) > min_orders` | Sửa | Đổi dấu > thành >= trên list đã chuẩn hóa để tính đúng khách có đủ min_orders đơn |
| `b not in result` và `append` | Giữ (trên mã chuẩn hóa) | Dùng để tránh thêm trùng mã khách vào kết quả ở giải pháp 1 |
| Giá trị trả về `result` | Sửa | Thêm result.sort() trước khi trả về để danh sách xếp tăng dần theo mã |
| Lời giải thích "O(n), bộ nhớ phụ O(1)" | Loại bỏ | Sai hoàn toàn, thực tế là O(n^2) thời gian và O(n) bộ nhớ phụ |

## 5. Giải pháp thứ hai

Ý tưởng:
Chuẩn hóa toàn bộ mã khách sang chữ hoa, xóa khoảng trắng vào một list mới rồi sắp xếp tăng dần trước. Khi đã sắp xếp thì các đơn của cùng một khách sẽ đứng liền kề nhau, chỉ cần duyệt qua đúng 1 lần để đếm độ dài từng cụm giống nhau; cụm nào >= min_orders thì đưa vào kết quả (và kết quả cũng tự động tăng dần sẵn).

Mã giả:
Nếu buyers rỗng thì trả về []
Tạo list cleaned gồm các mã đã .strip().upper() và sắp xếp tăng dần
Đặt result = [], current_code = cleaned[0], count = 1
Cho code chạy từ cleaned[1] đến hết cleaned:
  Nếu code == current_code thì count += 1
  Ngược lại:
    Nếu count >= min_orders thì thêm current_code vào result
    Đặt current_code = code, count = 1
Nếu count >= min_orders thì thêm current_code vào result
Trả về result

| Tiêu chí | Mã AI đã sửa | Giải pháp thứ hai |
|---|---|---|
| Thời gian (Big-O) | O(n^2) | O(n log n) |
| Bộ nhớ phụ (Big-O) | O(n) | O(n) |
| Thời gian đo với 50.000 đơn | ~90 giây (chậm do gọi count() lặp lại n lần) | 0.0162 giây |
| Dễ đọc | Ngắn gọn, rất dễ đọc | Dài hơn một chút nhưng vẫn dễ hiểu |
| Phù hợp với 100 đơn / 50.000 đơn | Ổn với 100 đơn; quá chậm với 50.000 đơn | Phù hợp cả 100 đơn lẫn 50.000 đơn |

Giải pháp chọn cho báo cáo quý và lý do:
Chọn giải pháp thứ hai (loyal_customers_fast) vì gian hàng lớn có tới 50.000 đơn mỗi quý và phải chạy cho nhiều gian hàng, dùng O(n log n) chỉ mất khoảng 0.016 giây thay vì 90 giây như O(n^2), vừa nhanh vừa đảm bảo đủ kết quả đúng và không sửa list đầu vào.
