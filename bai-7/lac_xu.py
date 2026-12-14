
"""Nghiệp vụ lọc người chơi minigame "Lắc xu" của Shopee.

Mỗi lượt tham gia ghi mã người dùng là số nguyên từ 0 đến MAX_ID (người dùng có thể lắc nhiều lần).
Danh sách lượt tham gia là list số nguyên theo thứ tự thời gian. Không dùng dict, set.
"""
import timeit 

MAX_ID = 999999
SAMPLE = [100245, 532001, 100245, 777777, 532001, 100245, 3, 888120]


def make_turns():
    """Có sẵn. Trả về bản sao các lượt mẫu."""
    return SAMPLE[:]  # Tạo một danh sách mới giống SAMPLE, tránh làm thay đổi danh sách gốc


def make_big_turns(n):
    """Có sẵn. n lượt giả lập, khoảng một nửa là người chơi lặp lại."""
    # Tạo danh sách gồm n mã người dùng bằng công thức cho trước
    # k chạy từ 0 đến n-1
    # % giúp giới hạn mã người dùng trong khoảng cho phép
    return [(k * 7919) % (n // 2 + 1) * 37 % (MAX_ID + 1) for k in range(n)]


def add_turn(turns, text):
    """Ghi một lượt; mã là số nguyên 0..MAX_ID (gõ đủ 6 chữ số hoặc ít hơn), sai báo ValueError("Mã người dùng phải là số từ 0 đến 999999")."""
    text = text.strip()
    try:
        user_id = int(str(text))
    except ValueError:
        raise ValueError("Mã người dùng phải là số từ 0 đến 999999")

    if user_id < 0 or user_id > MAX_ID:    # Kiểm tra mã có nằm trong khoảng từ 0 đến 999999 không
        raise ValueError("Mã người dùng phải là số từ 0 đến 999999")

    turns.append(user_id)
    return user_id 


def unique_v1(turns):
    """Giải pháp 1. List mã người chơi, mỗi người một lần, theo thứ tự lượt đầu tiên của họ; không làm đổi turns."""
    result = []  # Danh sách lưu các mã người chơi không trùng

    for user in turns:  # Duyệt từng mã người chơi trong danh sách ban đầu
        if user not in result:   # Kiểm tra mã user đã xuất hiện trong result chưa
            result.append(user)  # Nếu chưa có thì thêm vào kết quả
    return result  # Trả về danh sách mã không trùng


def unique_v2(turns):
    """Giải pháp 2: cùng kết quả với giải pháp 1, cách làm khác, nhanh hơn rõ rệt; 300.000 lượt trong 1 giây. Không dùng dict, set."""
    if not turns:  # Nếu danh sách rỗng thì không có gì để lọc
        return []

    seen = [False] * (MAX_ID + 1)   # Tạo ds ban đầu đều là False, mỗi vị trí tương ứng với một mã người dùng
    result = []  # Danh sách lưu các mã người chơi không trùng

    for user in turns:  # Duyệt từng mã người chơi trong danh sách ban đầu
        if not seen[user]:
            seen[user] = True  # Đánh dấu mã này đã xuất hiện
            result.append(user)  # Thêm mã vào kết quả
    return result  # Trả về danh sách mã không trùng


def count_turns(turns, user):
    """Số lượt của một mã."""
    count = 0  # biến đếm tổng số lượt chơi
    for item in turns:  # Duyệt từng mã trong danh sách
        if item == user:  # Nếu mã đang xét trùng với mã cần tìm
            count += 1 
    return count  # Trả về tổng số lượt của người chơi đó


def benchmark(sizes, number=1):
    """Với từng n trong sizes: trên make_big_turns(n): đo bằng timeit một lần mỗi giải pháp (ms). Trả về list bộ (n, ms 1, ms 2)."""
    results = []  # Danh sách lưu kết quả đo thời gian

    for n in sizes:  # Lần lượt thử từng kích thước dữ liệu
        turns = make_big_turns(n)  # Tạo danh sách có n lượt chơi
        
        # lambda giúp timeit gọi hàm không cần truyền đối số riêng
        # number là số lần chạy thử
        # Nhân 1000 để đổi giây sang mili-giây, chia number để lấy trung bình
        t1 = timeit.timeit(lambda: unique_v1(turns), number=number) * 1000 / number
        t2 = timeit.timeit(lambda: unique_v2(turns), number=number) * 1000 / number
        results.append((n, t1, t2))   # Lưu kích thước dữ liệu và thời gian chạy của hai giải pháp
    return results
