# Phân tích và thiết kế: xếp chuỗi đơn chờ đóng gói

## 1. Input / Output của sort_by_time

`sort_by_time(self)` không nhận tham số ngoài chuỗi hiện tại. Chuỗi mỗi nút có `code`, `minutes`, `next`.

- Chuỗi rỗng: `head`, `tail` đều `None`, `size` bằng 0, trả 0.
- Một nút: giữ nguyên nút đó, `head == tail`, trả 0.
- Chuỗi đã xếp: giữ thứ tự, đặt `tail` đúng nút cuối, trả đúng `n - 1`.
- Chuỗi chưa xếp: nối lại các nút hiện có, không tạo hoặc xóa nút; cùng phút giữ thứ tự ban đầu; trả số phép so sánh thời gian.
- Sau khi gọi, `size` không đổi và `tail.next` luôn `None`.

## 2. Insertion sort trên danh sách liên kết: giải thuật từng bước và lưu đồ

Phần “dịch sang phải rồi đặt vào ô trống” không thể làm trực tiếp vì nút sau không biết nút trước. Ta lấy từng nút khỏi chuỗi gốc, tách nó khỏi `next`, rồi chèn nút đó vào đúng vị trí trong một chuỗi đã xếp bằng cách duyệt từ `head`.

B1. Nếu chuỗi rỗng hoặc một nút, trả 0.
B2. Dùng `sorted_head`, `sorted_tail` để xây chuỗi mới.
B3. Lấy lần lượt nút `current` của chuỗi cũ; lưu `next_node` trước khi tách.
B4. Nếu `current.minutes >= sorted_tail.minutes`, nối vào cuối.
B5. Ngược lại, so sánh từ đầu để tìm nút đầu tiên có phút lớn hơn hoặc bằng `current.minutes`.
B6. Nối `current` trước nút đó; nếu chèn trước đầu, cập nhật `sorted_head`; các nút bằng nhau được giữ sau các nút bằng nhau để ổn định.
B7. Sau khi hết nút, gán lại `head`, `tail`, `tail.next = None`, trả tổng phép so sánh.

Lưu đồ:
```text
[Bắt đầu] -> [rỗng hoặc 1 nút?] -> Có -> [trả 0]
                                    -> Không -> [Lấy current]
                                                  -> [Nhớ next_node]
                                                  -> [Tách current]
                                                  -> [Như tail?]
                                                       |Có -> nối cuối
                                                       |Không -> quét từ đầu
                                                                  -> chèn trước nút phù hợp
                                                  -> [Còn nút?] -> Có quay lại
                                                                 -> Không cập nhật head/tail
```

## 3. Đạt n − 1 phép so sánh với chuỗi đã xếp

Luôn quét từ đầu làm mỗi nút mới có thể phải gặp cả chuỗi đã xếp nên chuỗi đã xếp tốn `n(n-1)/2` so sánh.

Cách này so sánh trước với `sorted_tail`. Với chuỗi đã xếp, nút mới lớn hơn hoặc bằng `tail` nên chỉ cần một phép so sánh rồi nối vào cuối. Vì mỗi nút sau nút đầu chỉ tốn một phép so sánh, tổng là `n - 1`.

## 4. Chạy tay ví dụ

| Nút lấy ra | Chuỗi đã xếp sau bước | Số phép so sánh |
|---|---|---|
| LZ101 (30) | LZ101 | 0 |
| LZ102 (10) | LZ102 -> LZ101 | 2 |
| LZ103 (45) | LZ102 -> LZ101 -> LZ103 | 4 |
| LZ104 (10) | LZ102 -> LZ104 -> LZ101 -> LZ103 | 7 |
| LZ105 (20) | LZ102 -> LZ104 -> LZ105 -> LZ101 -> LZ103 | 10 |

Các số trên là tổng cộng dồn của cách quét/kiểm tra tail. Cùng 10 phút, LZ102 đứng trước LZ104 vì chèn nút bằng nhau sau phần bằng nhau.

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| Rỗng | `head=None`, `tail=None`, 0 | Trả 0; đầu/cuối `None` |
| Một nút A(1) | Giữ nguyên, 0 | Trả 0; `tail=head` |
| Đã xếp 4 nút | Đúng thứ tự, 3 so sánh | 3 so sánh |
| Cùng phút B(10), D(10) | B đứng trước D | Test giữ thứ tự ổn định xanh |
| Tail A(30),B(50),C(10) | Xếp C,A,B; tail B | Test tail và thêm D(5) xanh |
| 3001 nút gần xếp | Dưới 10000 so sánh, dưới 0.5 giây | Test pytest xanh |

## 6. Độ phức tạp

Thời gian tốt nhất: `O(n)` với n nút đã xếp, đúng `n - 1` phép so sánh; nếu rỗng/một nút `O(1)`.
Thời gian xấu nhất: `O(n^2)` khi chuỗi giảm dần hoặc phải chèn ở đầu liên tiếp.
Giả trưng gần xếp: gần `O(n)` vì phần lớn nút được nối vào cuối/đầu gần đúng vị trí.
Bộ nhớ phụ: `O(1)`; thuật toán chỉ dùng con trỏ `previous`, `scan`, `current`, `next_node` và không tạo nút mới.

## 7. Nghiên cứu mở rộng

Thư viện thực tế thường dùng merge sort trên danh sách liên kết hoặc insertion sort khi chuỗi rất nhỏ/gần xếp. Merge sort chia chuỗi bằng con trỏ fast/slow, sắp từng nửa rồi trộn bằng nối lại `next`; nó tránh truy cập chỉ số vì danh sách đơn không hỗ trợ truy cập ngẫu nhiên, còn việc lấy phần tử ở vị trí i cần duyệt `i` nút.

Tôi đã tạo [nghien_cuu.py](/C:/IT301/ss17/20/nghien_cuu.py) để đo hai cách trên 3000 nút. Kết quả chạy tại Python 3.14.5 trên Windows 64-bit:

| Dữ liệu | Nối lại nút | Chép sang list rồi `sorted` |
|---|---|---|
| Gần xếp (3001 phần tử) | 0.001133 giây | 0.001031 giây |
| Xáo trộn 3000 nút | 0.108861 giây | 0.001312 giây |

Cách nối lại dùng bộ nhớ phụ `O(1)` và không cấp phát nút mới. Cách chép ra list dùng `O(n)` bộ nhớ cho danh sách tham chiếu; `sorted` thực hiện thêm tham số key và tạo thứ tự mới, rồi nối lại các nút với `O(n)` bộ nhớ phụ bám máy. Trong kịch bản thực tế gần xếp xong, nên giữ cách nối lại vì tận dụng gần O(n), không tạo list và phù hợp chuỗi chia sẻ. Khi chuỗi xáo trộn nặng, chấp nhận chép ra list là hợp lý nếu giới hạn bộ nhớ cho phép, vì tốc độ ổn định và triển khai với thư viện chuẩn đơn giản hơn.

Nguồn đã đọc:
- <https://www.geeksforgeeks.org/dsa/merge-sort-for-linked-list/>
- <https://docs.python.org/3/howto/sorting.html>

Nguồn đã đọc:
