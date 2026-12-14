
"""Chương trình menu dòng lệnh minigame Shopee. Chạy: python main.py"""
from lac_xu import make_turns, add_turn, unique_v1, unique_v2, count_turns, benchmark

SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SHOPEE - MINIGAME LẮC XU =====")
    print("1. Ghi lượt tham gia")
    print("2. Danh sách người chơi")
    print("3. Số lượt của một người")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    turns = make_turns()  # Tạo danh sách lượt chơi ban đầu

    while True:
        show_menu()

        try:
            choice = int(input("Chọn chức năng (1-5): "))
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

        match choice:
            case 1:
                try:
                    text = input("Mã người dùng: ")
                    user_id = add_turn(turns, text)
                    print(f"Đã ghi lượt của {user_id:06d}. Tổng {len(turns)} lượt.")
                except ValueError as e:
                    print(f"Lỗi: {e}")

            case 2:
                print("1. Giải pháp 1  2. Giải pháp 2")
                try:
                    sub_choice = int(input("Chọn giải pháp: "))
                except ValueError:
                    print("Lựa chọn không hợp lệ.")
                    continue
                if sub_choice == 1:
                    result = unique_v1(turns)
                elif sub_choice == 2:
                    result = unique_v2(turns)
                else:
                    print("Lựa chọn không hợp lệ.")
                    continue
                players = ", ".join(f"{user:06d}" for user in result[:10])
                print(f"{len(result)} người chơi: {players}")

            case 3:
                try:
                    text = input("Mã người dùng cần tìm: ")
                    user_id = int(text.strip())

                    if user_id < 0 or user_id > 999999:
                        raise ValueError

                    count = count_turns(turns, user_id)
                    print(f"{user_id:06d} đã lắc {count} lượt.")
                except ValueError:
                    print("Lỗi: Mã người dùng phải là số từ 0 đến 999999")

            case 4:
                print("Đang đo thời gian, vui lòng chờ...")
                results = benchmark(SIZES)
                print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
                for n, t1, t2 in results:
                    print(f"{n} | {t1:.3f} | {t2:.3f}")

            case 5:
                print("Đã khóa minigame. Tạm biệt!")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
