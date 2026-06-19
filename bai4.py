from abc import ABC, abstractmethod

# --- CẤU TRÚC CLASS & OBJECT ---

class Equipment(ABC):
    """Lớp trừu tượng quản lý trang bị. Bẫy 1: Không thể khởi tạo trực tiếp."""
    @abstractmethod
    def calculate_total_damage(self):
        pass


class Weapon(Equipment):
    def __init__(self, name, base_damage, upgrade_level=0):
        self.name = name
        self.base_damage = base_damage
        self.upgrade_level = upgrade_level

    def calculate_total_damage(self):
        return self.base_damage + (self.upgrade_level * 10)

    def __gt__(self, other):
        # Bẫy 2: Ngăn chặn so sánh với kiểu dữ liệu không phải vũ khí
        if not isinstance(other, Equipment):
            raise TypeError("Chỉ có thể dung hợp/so sánh giữa các trang bị!")
        return self.calculate_total_damage() > other.calculate_total_damage()

    def __add__(self, other):
        # Bẫy 2: Ngăn chặn dung hợp với số hoặc kiểu dữ liệu lạ
        if not isinstance(other, Equipment):
            raise TypeError("Chỉ có thể dung hợp/so sánh giữa các trang bị!")
        
        new_name = f"Fusion({self.name} + {other.name})"
        new_base_damage = self.base_damage + other.base_damage
        new_upgrade_level = self.upgrade_level + other.upgrade_level
        
        # Luôn trả về 1 Weapon thuần túy khi dung hợp
        return Weapon(new_name, new_base_damage, new_upgrade_level)


class MagicMixin:
    """Lớp hỗ trợ (Mixin) cung cấp thuộc tính phép thuật"""
    def __init__(self, magic_power):
        self.magic_power = magic_power

    def cast_glow(self):
        print("✨ Vũ khí phát sáng với sức mạnh phép thuật!")


class MagicSword(Weapon, MagicMixin):
    # Đa kế thừa
    def __init__(self, name, base_damage, upgrade_level, magic_power):
        # Bẫy 3: Gọi đúng hàm khởi tạo của cả 2 lớp cha
        Weapon.__init__(self, name, base_damage, upgrade_level)
        MagicMixin.__init__(self, magic_power)

    def calculate_total_damage(self):
        # Tái sử dụng logic tính sát thương vật lý, cộng thêm sát thương phép
        return super().calculate_total_damage() + self.magic_power


# --- NGHIỆP VỤ HỆ THỐNG MENU ---

class BlacksmithSystem:
    def __init__(self):
        self.inventory = []

    def show_inventory(self):
        """Chức năng 1: Xem kho"""
        print("\n--- KHO VŨ KHÍ CỦA NGƯỜI CHƠI ---")
        if not self.inventory:
            print("Kho vũ khí hiện đang trống.")
            print("Vui lòng rèn vũ khí bằng Chức năng 2 hoặc Chức năng 3.")
            return

        print(f"{'STT':<4} | {'Tên vũ khí':<25} | {'Loại':<12} | {'Cấp':<5} | {'Sát thương tổng'}")
        print("-" * 70)
        for idx, item in enumerate(self.inventory, 1):
            item_type = item.__class__.__name__
            damage = item.calculate_total_damage()
            print(f"{idx:<4} | {item.name:<25} | {item_type:<12} | {item.upgrade_level:<5} | {damage}")

    def forge_weapon(self):
        """Chức năng 2: Rèn Weapon"""
        print("\n--- RÈN VŨ KHÍ VẬT LÝ ---")
        name = input("Nhập tên vũ khí: ").strip().title()
        try:
            base_dmg = int(input("Nhập sát thương gốc: "))
            if base_dmg <= 0:
                print("❌ Giá trị phải lớn hơn 0!")
                return
                
            upgrade_lvl = int(input("Nhập cấp cường hóa: "))
            if upgrade_lvl <= 0:
                print("❌ Giá trị phải lớn hơn 0!")
                return

            new_weapon = Weapon(name, base_dmg, upgrade_lvl)
            self.inventory.append(new_weapon)
            print("\n>> Rèn vũ khí vật lý thành công!")
            print(f"Tên vũ khí: {new_weapon.name}")
            print("Loại: Weapon")
            print(f"Cấp cường hóa: {new_weapon.upgrade_level}")
            print(f"Sát thương tổng: {new_weapon.calculate_total_damage()}")

        except ValueError:
            print("❌ Vui lòng nhập số hợp lệ!")

    def forge_magic_sword(self):
        """Chức năng 3: Rèn MagicSword"""
        print("\n--- RÈN KIẾM MA THUẬT ---")
        name = input("Nhập tên kiếm ma thuật: ").strip().title()
        try:
            base_dmg = int(input("Nhập sát thương gốc: "))
            upgrade_lvl = int(input("Nhập cấp cường hóa: "))
            magic_pwr = int(input("Nhập sức mạnh phép thuật: "))

            if base_dmg <= 0 or upgrade_lvl <= 0 or magic_pwr <= 0:
                print("❌ Giá trị phải lớn hơn 0!")
                return

            new_magic_sword = MagicSword(name, base_dmg, upgrade_lvl, magic_pwr)
            self.inventory.append(new_magic_sword)
            print("\n>> Rèn kiếm ma thuật thành công!")
            print(f"Tên vũ khí: {new_magic_sword.name}")
            print("Loại: MagicSword")
            print(f"Cấp cường hóa: {new_magic_sword.upgrade_level}")
            print(f"Sát thương gốc: {new_magic_sword.base_damage}")
            print(f"Sức mạnh phép thuật: {new_magic_sword.magic_power}")
            print(f"Sát thương tổng: {new_magic_sword.calculate_total_damage()}")

        except ValueError:
            print("❌ Vui lòng nhập số hợp lệ!")

    def appraise_weapons(self):
        """Chức năng 4: Thẩm định (So sánh >)"""
        print("\n--- THẨM ĐỊNH VŨ KHÍ ---")
        if len(self.inventory) < 2:
            print("Cần ít nhất 2 vũ khí trong kho để thẩm định!")
            return

        w1 = self.inventory[0]
        w2 = self.inventory[1]

        print("Vũ khí thứ nhất:")
        print(f"{w1.name} | Loại: {w1.__class__.__name__} | Sát thương: {w1.calculate_total_damage()}\n")
        print("Vũ khí thứ hai:")
        print(f"{w2.name} | Loại: {w2.__class__.__name__} | Sát thương: {w2.calculate_total_damage()}\n")

        if w1 > w2:
            print(f"Kết quả: {w1.name} mạnh hơn {w2.name}.")
        elif w2 > w1:
            print(f"Kết quả: {w2.name} mạnh hơn {w1.name}.")
        else:
            print("Kết quả: Hai vũ khí có sức mạnh ngang nhau.")

    def fuse_weapons(self):
        """Chức năng 5: Dung hợp (Toán tử +)"""
        print("\n--- DUNG HỢP VŨ KHÍ ---")
        if len(self.inventory) < 2:
            print("Cần ít nhất 2 vũ khí trong kho để dung hợp!")
            return

        w1 = self.inventory[0]
        w2 = self.inventory[1]

        print("Đang dung hợp 2 vũ khí đầu tiên trong kho...\n")
        print(f"Vũ khí 1: {w1.name} | Cấp: {w1.upgrade_level} | Sát thương gốc: {w1.base_damage}")
        print(f"Vũ khí 2: {w2.name} | Cấp: {w2.upgrade_level} | Sát thương gốc: {w2.base_damage}")

        try:
            # Kích hoạt dunder method __add__
            fused_weapon = w1 + w2 
            
            # Xóa 2 vũ khí cũ, thêm vũ khí mới
            self.inventory.pop(0) 
            self.inventory.pop(0)
            self.inventory.insert(0, fused_weapon)

            print("\n>> Dung hợp vũ khí thành công!")
            print(f"Đã xóa khỏi kho: {w1.name}")
            print(f"Đã xóa khỏi kho: {w2.name}\n")
            print(f"Vũ khí mới: {fused_weapon.name}")
            print(f"Loại: {fused_weapon.__class__.__name__}")
            print(f"Cấp cường hóa: {fused_weapon.upgrade_level}")
            print(f"Sát thương tổng: {fused_weapon.calculate_total_damage()}")
            
        except TypeError as e:
            print(f"❌ Lỗi: {e}")

    def run(self):
        while True:
            print("\n===== LÒ RÈN VŨ KHÍ RIKKEI STUDIOS ===================")
            print("1. Xem kho vũ khí & Sát thương tổng")
            print("2. Rèn Vũ khí Vật lý (Tạo Weapon)")
            print("3. Rèn Kiếm Ma Thuật (Tạo MagicSword)")
            print("4. Thẩm định vũ khí (So sánh lớn hơn)")
            print("5. Dung hợp vũ khí (Cộng dồn cấp độ)")
            print("6. Thoát game")
            print("======================================================")
            
            choice = input("Chọn chức năng (1-6): ").strip()
            if choice == '1': self.show_inventory()
            elif choice == '2': self.forge_weapon()
            elif choice == '3': self.forge_magic_sword()
            elif choice == '4': self.appraise_weapons()
            elif choice == '5': self.fuse_weapons()
            elif choice == '6':
                print("Thoát Lò Rèn. Hẹn gặp lại Anh hùng!")
                break
            else:
                print("Lựa chọn không hợp lệ. Vui lòng thử lại!")


if __name__ == "__main__":
    app = BlacksmithSystem()
    app.run()