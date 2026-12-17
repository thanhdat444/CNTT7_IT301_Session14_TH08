# PHÂN TÍCH BÀI TOÁN – COOLMATE QUẢN LÝ TỒN KHO

## 1. Mục tiêu bài toán

Xây dựng chương trình quản lý tồn kho theo mã SKU cho Coolmate bằng Python.

Chương trình hỗ trợ các chức năng:
- Tra cứu số lượng tồn kho theo mã SKU.
- Nhập thêm hàng vào kho.
- Xuất hàng khỏi kho.
- Chuyển đổi giữa hai giải pháp lưu trữ tồn kho.
- Đo và so sánh hiệu năng của hai giải pháp.

## 2. Phân tích cấu trúc dữ liệu

Bài toán sử dụng hai giải pháp lưu trữ khác nhau.

### 2.1. StockV1 – Sử dụng List

- Lưu dữ liệu bằng danh sách `_rows`.
- Mỗi phần tử gồm mã SKU và số lượng tồn kho.
- Khi tìm kiếm, chương trình duyệt lần lượt từng phần tử.
- Khi thêm hàng, nếu SKU đã tồn tại thì cập nhật số lượng, nếu chưa có thì thêm mới.

Độ phức tạp:
- Thêm hàng: O(n).
- Xuất hàng: O(n).
- Tra cứu: O(n).
- Lấy số lượng SKU: O(1).

### 2.2. StockV2 – Sử dụng Hash Table

- Sử dụng Hash Table kết hợp phương pháp nối chuỗi (Chaining).
- Dữ liệu được lưu trong các bucket.
- Sử dụng hàm `hash(sku)` để xác định vị trí lưu trữ.
- Khi có nhiều SKU trùng vị trí, các phần tử được lưu chung trong một bucket.
- Khi hệ số tải vượt quá 0.75, bảng sẽ tăng gấp đôi dung lượng và phân bố lại dữ liệu.

Độ phức tạp:
- Thêm hàng: O(1) trung bình.
- Xuất hàng: O(1) trung bình.
- Tra cứu: O(1) trung bình.
- Lấy số lượng SKU: O(1).

Trong trường hợp xấu nhất, các thao tác trên Hash Table có thể đạt O(n).

## 3. Phân tích các chức năng chính

### 3.1. Khởi tạo dữ liệu

Hàm `make_store()` tạo kho hàng và khởi tạo sẵn 6 mã SKU cùng số lượng tương ứng.

Hàm cho phép lựa chọn giải pháp lưu trữ thông qua tham số `cls`.

### 3.2. Nhập kho và xuất kho

- Hàm `add()` dùng để tăng số lượng hàng trong kho.
- Hàm `take()` dùng để giảm số lượng hàng trong kho.
- Nếu mã SKU không tồn tại, chương trình thông báo lỗi.
- Nếu số lượng tồn kho không đủ để xuất, chương trình cũng thông báo lỗi.

### 3.3. Tra cứu tồn kho

Hàm `qty()` tìm mã SKU và trả về số lượng hàng hiện có.

### 3.4. Kiểm tra dữ liệu đầu vào

Hàm `parse()` xử lý chuỗi nhập vào theo định dạng:

`SKU x SỐ_LƯỢNG`

Các điều kiện kiểm tra:
- SKU có độ dài từ 3 đến 15 ký tự.
- SKU chỉ chứa chữ cái ASCII, chữ số và dấu gạch ngang.
- Số lượng nằm trong khoảng từ 1 đến 10000.
- Dữ liệu không đúng định dạng sẽ phát sinh `ValueError`.

### 3.5. Chuyển đổi giải pháp lưu trữ

Hàm `switch()` chuyển dữ liệu từ StockV1 sang StockV2 hoặc ngược lại.

Quá trình chuyển đổi:
1. Lấy danh sách dữ liệu hiện tại bằng `pairs()`.
2. Tạo đối tượng lưu trữ mới.
3. Duyệt từng mã SKU và số lượng.
4. Thêm dữ liệu vào đối tượng mới.
5. Cập nhật `store.stock` sang đối tượng mới.

Nhờ đó, dữ liệu tồn kho được giữ nguyên khi chuyển đổi giải pháp.

### 3.6. Đo hiệu năng

Hàm `workload()` tạo dữ liệu và thực hiện các thao tác thêm, xuất và tra cứu.

Hàm `benchmark()` sử dụng thư viện `timeit` để đo thời gian thực thi của StockV1 và StockV2 với các kích thước dữ liệu khác nhau.

Kết quả được chuyển đổi sang đơn vị mili giây (ms) để thuận tiện so sánh.

## 4. So sánh hai giải pháp

| Tiêu chí | StockV1 | StockV2 |
|---|---|---|
| Cấu trúc dữ liệu | List | Hash Table |
| Cách tìm kiếm | Duyệt tuần tự | Tính vị trí bằng hash |
| Tra cứu trung bình | O(n) | O(1) |
| Thêm hàng trung bình | O(n) | O(1) |
| Xuất hàng trung bình | O(n) | O(1) |
| Độ phức tạp bộ nhớ | O(n) | O(n) |
| Ưu điểm | Đơn giản, dễ triển khai | Tra cứu nhanh khi dữ liệu lớn |
| Nhược điểm | Chậm khi dữ liệu tăng | Cần xử lý va chạm và mở rộng bảng |

## 5. Kết luận

Qua bài toán quản lý tồn kho Coolmate, có thể thấy việc lựa chọn cấu trúc dữ liệu ảnh hưởng trực tiếp đến hiệu năng chương trình.

StockV1 sử dụng List nên dễ hiểu và dễ triển khai, phù hợp với dữ liệu nhỏ.

StockV2 sử dụng Hash Table giúp tăng tốc độ thêm, xuất và tra cứu hàng hóa trong trường hợp trung bình, đặc biệt khi số lượng SKU lớn.

Thông qua chức năng benchmark, có thể đo lường và so sánh thời gian thực thi thực tế của hai giải pháp để đánh giá hiệu quả của từng cấu trúc dữ liệu.