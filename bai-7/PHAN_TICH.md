# Phân tích và thiết kế: minigame Shopee

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Mã người dùng (str) | Thêm mã vào cuối danh sách và thông báo số lượt hiện tại | Mã `0` và `999999` hợp lệ; `000003` là mã 3, Mã `< 0`, `> 999999`, có chữ hoặc rỗng in thông báo lỗi |
| 2 | Lựa chọn giải pháp 1 hoặc 2 (int) | In <k> người chơi: (10 mã đầu, mã in đủ 6 chữ số).  | Người lắc nhiều lần chỉ xuất hiện 1 lần ở vị trí lượt đầu tiên, Danh sách rỗng trả list rỗng (`0 người chơi:`) |
| 3 | Mã người dùng (str) | Đếm, in số lượt tham gia của mã đó, `0`, `999999`, `000003` hợp lệ, danh sách rỗng trả 0, mã ngoài `0–999999`, có chữ, âm hoặc trống -> in thông báo lỗi |
| 4 | - | In bảng `n \| giải pháp 1 (ms) \| giải pháp 2 (ms)` | Dữ liệu lớn tạo mới để đo không làm thay đổi danh sách lượt hiện tại |
| 5 | Lựa chọn 1–5 (int) | Thoát chương trình và in mata ou | Nhập lựa chọn menu sai in thông báo lỗi và in lại menu chính |

## 2. Luồng chương trình

Hiển thị menu chính (1 đến 5) và nhận lựa chọn từ người dùng:
   - Chọn 1: Nhập mã người dùng; kiểm tra là số nguyên trong `0–999999`. Nếu sai -> in lỗi và quay lại menu. Nếu đúng -> thêm vào cuối danh sách lượt và in xác nhận (mã 6 chữ số + tổng số lượt).
   - Chọn 2: Hiển thị menu phụ (1. Giải pháp 1  2. Giải pháp 2) và đọc lựa chọn. Nếu không phải 1 hoặc 2 -> in lỗi và quay lại menu chính, đúng -> gọi `unique_v1` hoặc `unique_v2` rồi in `<k> người chơi: ... (tối đa 10 mã đầu, định dạng đủ 6 chữ số).
   - Chọn 3: Nhập mã người dùng (`0–999999`); nếu sai -> in lỗi và quay lại menu. Nếu đúng -> đếm số lần xuất hiện trong danh sách lượt và in kết quả.
   - Chọn 4: Đo thời gian chạy `unique_v1` và `unique_v2` với `n = 2.000, 4.000, 8.000`, rồi in bảng so sánh theo `ms`.
   - Chọn 5: Thoát vòng lặp và kết thúc chương trình.
   - Nhập khác 1–5: In thông báo lỗi lựa chọn và hiển thị lại menu chính.

## 3. Hai giải pháp

### Giải pháp 1

- Ý tưởng: Dùng một list `ket_qua` rỗng. Duyệt lần lượt từng lượt lắc từ đầu đến cuối; với mỗi mã, kiểm tra xem mã đã có trong `ket_qua` chưa (`not in ket_qua`), nếu chưa có thì `append` vào cuối `ket_qua`.
- Minh họa trên 8 lượt mẫu (ví dụ 8 lượt có 5 người chơi `100245, 532001, 777777, 3, 888120`, trong đó `100245` lắc ở lượt 1, 3, 6):
  - Lượt 1 (`100245`): dò `[]` -> chưa có -> `ket_qua = [100245]`
  - Lượt 2 (`532001`): dò `[100245]` -> chưa có -> `ket_qua = [100245, 532001]`
  - Lượt 3 (`100245`): dò `[100245, 532001]` -> gặp ngay ở đầu -> bỏ qua
  - Lượt 4 (`777777`): dò hết 2 phần tử -> chưa có -> `ket_qua = [100245, 532001, 777777]`
  - Lượt 5 (`3`): dò hết 3 phần tử -> chưa có -> `ket_qua = [100245, 532001, 777777, 3]`
  - Lượt 6 (`100245`): gặp ở vị trí đầu -> bỏ qua
  - Lượt 7 (`888120`): dò hết 4 phần tử -> chưa có -> `ket_qua = [100245, 532001, 777777, 3, 888120]`
  - Lượt 8 (`532001`): gặp trong `ket_qua` -> bỏ qua
- Mã giả:
  ```text
  hàm unique_v1(luot_lac):
      ket_qua = []
      với mỗi ma trong luot_lac:
          nếu ma chưa có trong ket_qua:
              thêm ma vào cuối ket_qua
      trả về ket_qua
  ```
- Số phần tử bị xét trong trường hợp xấu nhất: Khi toàn bộ n lượt là n người chơi khác nhau hoàn toàn, ở lượt thứ i phải dò hết i - 1 phần tử đã có trong `ket_qua` nên tổng số phần tử phải xét là `0 + 1 + 2 + ... + (n - 1) = n * (n - 1) / 2` (xấp xỉ `n^2 / 2`, độ phức tạp `O(n^2)`)

### Giải pháp 2

- Điểm mấu chốt dựa vào dữ liệu: Mã người dùng luôn là số nguyên nằm trong đoạn cố định từ 0 đến 999999, nhờ đó có thể dùng chính mã người dùng làm chỉ số mảng trong một list đánh dấu (mảng đếm trực tiếp), tra cứu trạng thái đã gặp hay chưa chỉ mất O(1) mà không cần dict hay set
- Ý tưởng: Tạo list đánh dấu seen = [False] * 1000000 giống biến cắm cờ và result = [], duyệt từng mã theo đúng thứ tự lượt lắc: nếu seen[ma] đang là False thì đổi thành True và append đó mà vào result; nếu đã là True thì bỏ qua ngay.
- Minh họa trên 8 lượt mẫu:
  - Khởi tạo `da_thay` gồm `1.000.000` ô đều là `False`, `ket_qua = []`
  - Lượt 1 (`100245`): `da_thay[100245]` là `False` -> bật `True`, `ket_qua = [100245]`
  - Lượt 2 (`532001`): `da_thay[532001]` là `False` -> bật `True`, `ket_qua = [100245, 532001]`
  - Lượt 3 (`100245`): kiểm tra trực tiếp `da_thay[100245]` đã là `True` -> bỏ qua ngay sau 1 bước
  - Lượt 4, 5, 7 (`777777`, `3`, `888120`): ô tương ứng đang `False` -> bật `True`, lần lượt thêm vào `ket_qua`
  - Lượt 6 (`100245`), lượt 8 (`532001`): ô tương ứng đã `True` -> bỏ qua ngay
  - Kết quả cuối: `[100245, 532001, 777777, 3, 888120]`
- Mã giả:
  ```text
  hàm unique_v2(luot_lac):
      da_thay = list gồm 1.000.000 giá trị False
      ket_qua = []
      với mỗi ma trong luot_lac:
          nếu da_thay[ma] là False:
              da_thay[ma] = True
              thêm ma vào cuối ket_qua
      trả về ket_qua
  ```

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | O(n^2) | O(n) |
| Bộ nhớ phụ (getsizeof) | Chỉ tốn bộ nhớ cho list ket_qua | Mảng da_thay = [False] * 1_000_000 đo bằng sys.getsizeof tốn ~8 MB, cộng thêm list ket_qua |
| Độ dễ đọc | Rất ngắn gọn, quen thuộc | Khó hơn, logic phức tạp hơn |
| Dễ bảo trì | Không phụ thuộc giới hạn giá trị của mã người dùng | Phụ thuộc dải mã 0–999999; nếu hệ thống tăng số chữ số mã thì phải tăng kích thước mảng da_thay |
| Phù hợp đợt 12.12 | Không phù hợp: hàng trăm nghìn lượt sẽ treo/rất chậm | Rất phù hợp: chỉ dùng list theo ràng buộc hệ thống, xử lý nhanh hơn |

Phiên bản Python, máy đo: Ver Python 3.14.5
Máy đo: Host Name:                 MSI
OS Name:                   Microsoft Windows 11 Home Single Language
OS Version:                10.0.22631 N/A Build 22631
OS Manufacturer:           Microsoft Corporation
OS Configuration:          Standalone Workstation
OS Build Type:             Multiprocessor Free
Registered Owner:          PC
Registered Organization:   
Product ID:                00356-24678-27041-AAOEM
Original Install Date:     25/07/2024, 2:51:30 CH
System Boot Time:          07/12/2026, 12:46:44 CH
System Manufacturer:       Micro-Star International Co., Ltd.
System Model:              Thin GF63 12VE
System Type:               x64-based PC
Processor(s):              1 Processor(s) Installed.
                           [01]: Intel64 Family 6 Model 154 Stepping 3 GenuineIntel ~2000 Mhz
BIOS Version:              American Megatrends International, LLC. E16R8IMS.10B, 24/05/2023
Windows Directory:         C:\Windows
System Directory:          C:\Windows\system32
Boot Device:               \Device\HarddiskVolume1
System Locale:             en-us;English (United States)
Input Locale:              en-us;English (United States)
Time Zone:                 (UTC+07:00) Bangkok, Hanoi, Jakarta
Total Physical Memory:     16.085 MB
Available Physical Memory: 4.177 MB
Virtual Memory: Max Size:  25.813 MB
Virtual Memory: Available: 7.500 MB
Virtual Memory: In Use:    18.313 MB

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 2.000 | 19.88 | 5.99 |
| 4.000 | 66.18 | 4.41 |
| 8.000 | 275.41 | 3.94 |

Lựa chọn và lý do: Chọn Giải pháp 2, vì xử lý nhanh hơn nhiều so với giải pháp 1, cũng như chỉ có độ khó chỉ có O(n)