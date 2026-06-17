# 1: lỗi vì quên hàm super() nên chua có thuộc tính name trong hàm .đã thiếu super()__init__(name,hp,...)
# 2:có thể gọi trực tiếp tên hàm cha  :Character.__init__(self, name, hp, attack_power)
# 3:lỗi tên là  TypeError;vô tắc dụng vì trong python không tự hiểu so sánh giữa cj 
# 4:cần khai báo __gt__; hàm này nhận 2 tham số 

# code:
# Lớp cha: Nhân vật cơ bản
class Character:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

# Lớp con: Chiến binh cận chiến
class Warrior(Character):
    def __init__(self, name, hp, attack_power, bonus_armor):
        # SỬA LỖI 1: Triệu hồi hàm khởi tạo của lớp cha để kế thừa thuộc tính
        super().__init__(name, hp, attack_power)
        self.bonus_armor = bonus_armor

    def get_total_power(self):
        # Tính tổng sức mạnh chiến đấu
        return self.attack_power + self.bonus_armor

    # SỬA LỖI 2: Nạp chồng toán tử '>' (Greater Than) bằng Magic Method
    def __gt__(self, other):
        # Kiểm tra xem đối tượng so sánh có cùng thuộc lớp Warrior không
        if isinstance(other, Warrior):
            return self.get_total_power() > other.get_total_power()
        return NotImplemented


# --- KỊCH BẢN MATCHMAKING SAU KHI SỬA LỖI ---

# Tạo 2 đối tượng chiến binh
w1 = Warrior("Arthur", 1000, 150, 50)   # Sức mạnh tổng: 150 + 50 = 200
w2 = Warrior("Lancelot", 900, 180, 10) # Sức mạnh tổng: 180 + 10 = 190

# In thông báo xuất trận
print(f"Chiến binh {w1.name} xuất trận!")

# So sánh sức mạnh bằng toán tử > trực tiếp giữa 2 đối tượng
if w1 > w2:
    print(f"{w1.name} mạnh hơn {w2.name}!")
else:
    print(f"{w2.name} mạnh hơn hoặc hòa!")