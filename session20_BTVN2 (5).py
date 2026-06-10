# Dữ liệu tuyển thủ: (Tên, Số trận đấu, MMR)
players_data = [
    ("Levi", 120, 2500),
    ("SofM", 150),
    ("Optimus", 100, "N/A")
]
def calculate_reward(matches, mmr):
    return (matches * 10) + (mmr * 0.5)

def display_rewards(players):
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    for player in players:
        try:
            player_name, matches, mmr = player
            reward = calculate_reward(matches, int(mmr))
            print(f"Tuyển thủ {player_name} nhận được {reward} RP")
        except ValueError:
            print(f"Lỗi dữ liệu của {player[0]}: MMR không hợp lệ")
        except IndexError:
            print(f"Lỗi dữ liệu của {player[0]}: Thiếu trường MMR")
        except Exception:
            print(f"Lỗi không xác định với tuyển thủ {player[0]}")
display_rewards(players_data)

