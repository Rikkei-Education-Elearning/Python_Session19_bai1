# Chương trình in ra lỗi chia cho 0 vì có thông tin của tuyển thủ ShowMaker không chết mạng nào nhưng chương trình vẫn tính nên lỗi 
# Nếu xóa ShowMaker ra khỏi data thì chươg trình sẽ hiển thị ra lỗi value eror vì thông tin của tuyển thủ Chovy có một dãy string là 'ba'
# Cách đặt tên biến ban đầu rất khó hiểu. nên đổi các biến này thành kills, deaths, assists hoặc là player_kills,...
# việc tách hàm ra giúp code nhìn gọn hơn và không lặp lại nhiều lần tuân thủ đúng quy tắc DRY 
# Dữ liệu thống kê: (Tên tuyển thủ, Kills, Deaths, Assists)
data = [
    ("Faker", "10", "2", "8"),      # Tuyển thủ 1: Dữ liệu bình thường
    ("ShowMaker", "15", "0", "10"), # Tuyển thủ 2: Không chết mạng nào (Deaths = 0)
    ("Chovy", "12", "ba", "5")      # Tuyển thủ 3: Lỗi API trả về chữ 'ba' thay vì số 3
]

def calculte_kda(tuyen_thu: tuple):
    kills = tuyen_thu[1]
    deaths = tuyen_thu[2]
    assists = tuyen_thu[3]

    # Ép kiểu và tính toán trực tiếp
    kda = (int(kills) + int(assists)) / int(deaths)
    return kda

# Hàm xử lý dồn cục, đặt tên biến kém
def tinh_toan(ds):
    print("--- BẢNG XẾP HẠNG KDA ---")
    for tuyen_thu in ds:
        name = tuyen_thu[0]
        try:
            kda = calculte_kda(tuyen_thu=tuyen_thu)
        except ValueError:
            print(f"dữ liệu của tuyển thủ {name} không hợp lệ")
            continue
        except ZeroDivisionError:
            print(f"tuyển thủ {name} có KDA hoàn hảo!")
            continue
        print("Tuyển thủ", name, "có chỉ số KDA là:", kda)

# Chạy hệ thống
tinh_toan(data)