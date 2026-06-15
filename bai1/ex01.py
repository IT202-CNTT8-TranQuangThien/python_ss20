# Lỗi ZeroDivisionError: division by zero: * Nguyên nhân: Tuyển thủ ShowMaker có Deaths = 0. Khi đưa vào công thức, phép chia cho 0 không hợp lệ trong Python, khiến hệ thống bị sập (crash) lập tức do thiếu khối try...except.

# Lỗi ValueError (Nếu xử lý đến Chovy): * Nguyên nhân: Dữ liệu Deaths của Chovy bị lỗi định dạng chuỗi chữ ("ba"). Hàm int("ba") không thể ép kiểu sang số nguyên nên Python sẽ ném ra ngoại lệ này.

# Hạn chế về Clean Code & Cấu trúc:

# Đặt tên biến tối nghĩa (ds, x, n, k, d, a), vi phạm nguyên tắc code tự giải thích (Self-documenting code).

# Hàm viết dồn cục (Spaghetti code), ôm đồm quá nhiều việc, vi phạm nguyên tắc đơn nhiệm và không thể tái sử dụng (vi phạm quy tắc DRY).

# Dữ liệu thống kê: (Tên tuyển thủ, Kills, Deaths, Assists)

# sửa lỗi:  
tournament_stats = [
    ("Faker", "10", "2", "8"),  # Tuyển thủ 1: Dữ liệu bình thường
    ("ShowMaker", "15", "0", "10"),  # Tuyển thủ 2: Không chết mạng nào (Deaths = 0)
    ("Chovy", "12", "ba", "5")  # Tuyển thủ 3: Lỗi API trả về chữ 'ba' thay vì số 3
]


def calculate_kda(kills_str, deaths_str, assists_str):
    """
    Hàm chuyên biệt để ép kiểu dữ liệu và tính toán chỉ số KDA.
    Ném ra ValueError nếu lỗi định dạng chuỗi.
    Ném ra ZeroDivisionError nếu số lần deaths bằng 0.
    """
    kills = int(kills_str)
    deaths = int(deaths_str)
    assists = int(assists_str)

    if deaths == 0:
        raise ZeroDivisionError

    return (kills + assists) / deaths


def display_kda_leaderboard(player_data_list):
    """
    Hàm chính xử lý việc duyệt danh sách và hiển thị kết quả lên Console.
    Đã được bọc try...except để đảm bảo hệ thống không bị crash.
    """
    print("--- BẢNG XẾP HẠNG KDA ---")

    for player_record in player_data_list:
        # Unpack dữ liệu rõ ràng theo chuẩn Clean Code
        player_name, kills, deaths, assists = player_record

        try:
            # Gọi hàm module để tính KDA
            kda_result = calculate_kda(kills, deaths, assists)
            print(f"Tuyển thủ {player_name} có chỉ số KDA là: {kda_result:.1f}")

        except ZeroDivisionError:
            print(f"Tuyển thủ {player_name}: KDA Hoàn hảo (Perfect Game)!")

        except ValueError:
            print(f"Tuyển thủ {player_name}: Lỗi dữ liệu không hợp lệ!")

    print("--- HOÀN TẤT ---")


# Chạy hệ thống vận hành mượt mà tại giải đấu
display_kda_leaderboard(tournament_stats)