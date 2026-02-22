import random
import json
from datetime import datetime

def get_player_choice():
    """Validasi input player"""
    choices = ["gunting", "batu", "kertas"]
    while True:
        player = input("Masukkan pilihan (gunting/batu/kertas): ").strip().lower()
        if player in choices:
            return player
        print("❌ Input tidak valid! Hanya boleh: gunting, batu, atau kertas.")

def determine_winner(computer: str, player: str) -> str:
    """Logic pemenang pakai tuple (lebih clean)"""
    if computer == player:
        return "🤝 Draw"
    
    win_conditions = {("gunting", "batu"), ("batu", "kertas"), ("kertas", "gunting")}
    if (computer, player) in win_conditions:
        return "🎉 You WIN!"
    return "😢 You LOSE"

def save_history(history):
    """Simpan riwayat permainan ke JSON (pro practice)"""
    try:
        with open("rps_history.json", "a") as f:
            json.dump({"timestamp": datetime.now().isoformat(), "history": history}, f)
            f.write("\n")
    except:
        pass  # ignore kalau gagal save

def play_game():
    print("🌟 GAME GUNTING - BATU - KERTAS 🌟\n")
    
    while True:
        try:
            rounds = int(input("Mau main berapa ronde? (1-50): "))
            if 1 <= rounds <= 50:
                break
            print("Masukkan angka 1-50!")
        except ValueError:
            print("Harus angka!")
    
    player_score = computer_score = 0
    history = []
    
    for ronde in range(1, rounds + 1):
        print(f"\n--- Ronde {ronde}/{rounds} ---")
        player = get_player_choice()
        computer = random.choice(["gunting", "batu", "kertas"])
        
        print(f"Computer pilih: {computer}")
        result = determine_winner(computer, player)
        print(result)
        
        if "WIN" in result:
            player_score += 1
        elif "LOSE" in result:
            computer_score += 1
        
        history.append({"ronde": ronde, "player": player, "computer": computer, "result": result})
    
    print("\n" + "="*30)
    print(f"🏆 SKOR AKHIR: Kamu {player_score} - Computer {computer_score}")
    if player_score > computer_score:
        print("🎉 KAMU JUARA!")
    elif player_score < computer_score:
        print("Computer lebih beruntung kali ini 😅")
    else:
        print("Seri total!")
    
    save_history(history)
    print("Riwayat disimpan ke rps_history.json")

if __name__ == "__main__":
    while True:
        play_game()
        again = input("\nMau main lagi? (y/n): ").strip().lower()
        if again != 'y':
            print("Terima kasih sudah bermain! Sampai jumpa 👋")
            break
