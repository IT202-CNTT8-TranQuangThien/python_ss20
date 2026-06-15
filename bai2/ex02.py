# Lỗi IndexError: tuple index out of range tại dòng r = p[2]:
#
# Với Levi: Dữ liệu đầu vào đầy đủ 3 phần tử ("Levi", 120, 2500) (chỉ mục từ 0 đến 2), nên việc truy cập p[2] hoàn toàn hợp lệ.
#
# Với SofM: Dữ liệu bị khuyết thiếu từ API chỉ còn 2 phần tử ("SofM", 150) (chỉ mục tối đa là 1). Khi cố truy cập p[2], Python không tìm thấy chỉ mục số 2 nên ném ra lỗi IndexError làm sập chương trình.
#
# Lỗi ValueError tại vị trí tuyển thủ Optimus (Nếu sửa xong lỗi của SofM):
#
# Nguyên nhân: Điểm MMR của Optimus bị lỗi dữ liệu, trả về chuỗi ký tự "N/A". Khi chương trình chạy qua hàm ép kiểu int(r) (tương đương int("N/A")), Python không thể biến đổi một chuỗi chữ thành số nguyên nên hệ thống sẽ crash vì lỗi định dạng giá trị.
#
# Kỹ năng Debug với lệnh print("Đang xử lý:", p):
#
# Lệnh này đóng vai trò là một Trace log (vết bám dữ liệu). Khi chương trình bị sập, dòng dữ liệu được in ra cuối cùng ngay trước đoạn thông báo lỗi chính là nguyên nhân gây crash. Điều này giúp lập trình viên khoanh vùng và phát hiện ra ngay bản ghi bị lỗi (SofM) mà không cần đoán mò.
#
# Hạn chế về Clean Code:
#
# Đặt tên biến viết tắt một ký tự vô nghĩa (ds, p, t, m, r, b) làm code cực kỳ tối nghĩa, tăng gánh nặng nhận thức và gây khó khăn lớn cho việc bảo trì, phát triển hệ thống.

# Dữ liệu từ API: (Tên, Số trận, MMR)

# sửa lỗi
player_records = [
    ("Levi", 120, 2500),  # Dữ liệu chuẩn
    ("SofM", 150),  # Lỗi API: Bị thiếu mất trường MMR (Tuple chỉ có 2 phần tử)
    ("Optimus", 100, "N/A")  # Lỗi dữ liệu: Điểm MMR bị ghi chữ "N/A"
]


def calculate_bonus(matches, mmr_str):
    """
    Hàm chuyên biệt để ép kiểu điểm MMR và tính toán tiền thưởng RP.
    Ném ra ValueError nếu MMR không phải định dạng số hợp lệ.
    """
    mmr = int(mmr_str)
    return (matches * 10) + (mmr * 0.5)


def process_rp_rewards(records_list):
    """
    Hàm chính duyệt danh sách tuyển thủ và in kết quả thưởng RP.
    Sử dụng try...except để cô lập lỗi, giúp vòng lặp không bị gián đoạn.
    """
    print("--- BẢNG TÍNH THƯỞNG RP ---")

    for record in records_list:
        try:
            # Lấy tên tuyển thủ (luôn ở index 0)
            player_name = record[0]

            # Khối lệnh có thể gây ra IndexError nếu tuple thiếu phần tử
            matches = record[1]
            mmr_data = record[2]

            # Gọi hàm tính toán (có thể gây ra ValueError)
            bonus_rp = calculate_bonus(matches, mmr_data)
            print(f"Tuyển thủ {player_name} nhận được {bonus_rp:.1f} RP")

        except IndexError:
            # Xử lý khi tuple bị thiếu thông tin (như trường hợp SofM)
            # Vì thiếu dữ liệu index 0 có thể vẫn có hoặc không, ta lấy từ record[0] nếu có thể
            player_name = record[0] if len(record) > 0 else "Ẩn danh"
            print(f"Tuyển thủ {player_name}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue  # Tiếp tục chạy tuyển thủ phía sau

        except ValueError:
            # Xử lý khi lỗi ép kiểu dữ liệu MMR (như trường hợp Optimus)
            print(f"Tuyển thủ {player_name}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue  # Tiếp tục chạy tuyển thủ phía sau

    print("--- HOÀN TẤT ---")


# Vận hành hệ thống trao thưởng
process_rp_rewards(player_records)