blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]


def is_empty(s):
    return len(s.strip()) == 0


def normalize_code(code):
    return code.strip().upper()


def normalize_name(name):
    return name.replace("-", " ").strip().title()


def validate_volume(v):
    return v.isdigit() and int(v) > 0


def find_blood_index(inv, code):
    code = code.strip().upper()
    for i, item in enumerate(inv):
        if item.split("-")[0] == code:
            return i
    return -1


def display_inventory(inv):
    print("\n--- DANH SACH KHO MAU ---")

    if not inv:
        print("Kho mau hien khong co du lieu.")
        return

    total = 0

    print("Ma | Nguoi Hien | Nhom | The tich | Han")
    print("-" * 60)

    for item in inv:
        code, name, group, volume, expiry = item.split("-")
        total += int(volume)
        print(f"{code:<5} | {name:<15} | {group:<4} | {volume:<7} | {expiry}")

    print("-" * 60)
    print(f"Tong the tich mau trong kho: {total} ml")


def add_blood_bag(inv):
    print("\n--- NHAP TUI MAU MOI ---")

    code = input("Nhap ma tui mau: ")
    if is_empty(code):
        print("Ma tui mau khong duoc de trong!")
        return

    code = normalize_code(code)

    if find_blood_index(inv, code) != -1:
        print(f"Loi: Ma tui mau {code} da ton tai!")
        return

    name = input("Nhap ten nguoi hien: ")
    if is_empty(name):
        print("Ten nguoi hien khong duoc de trong!")
        return
    name = normalize_name(name)

    group = input("Nhap nhom mau: ").strip().upper()
    if is_empty(group):
        print("Nhom mau khong duoc de trong!")
        return

    volume = input("Nhap the tich (ml): ")
    if not validate_volume(volume):
        print("Loi: The tich phai la so nguyen lon hon 0!")
        return

    expiry = input("Nhap ngay het han: ").strip()
    if is_empty(expiry):
        print("Ngay het han khong duoc de trong!")
        return

    inv.append(f"{code}-{name}-{group}-{volume}-{expiry}")
    print(f"Thanh cong: Da nhap tui mau {code} vao kho!")


def update_expiry(inv):
    print("\n--- CAP NHAT HAN SU DUNG ---")

    code = input("Nhap ma tui mau: ")
    if is_empty(code):
        print("Ma tui mau khong duoc de trong!")
        return

    idx = find_blood_index(inv, code)

    if idx == -1:
        print(f"Loi: Khong tim thay tui mau {code.strip().upper()} trong kho!")
        return

    parts = inv[idx].split("-")

    new_expiry = input("Nhap ngay het han moi: ").strip()
    if is_empty(new_expiry):
        print("Ngay het han khong duoc de trong!")
        return

    parts[4] = new_expiry
    inv[idx] = "-".join(parts)

    print(f"Thanh cong: Da cap nhat han cho tui mau {parts[0]}!")


def remove_blood_bag(inv):
    print("\n--- XUAT / HUY TUI MAU ---")

    code = input("Nhap ma tui mau: ")
    if is_empty(code):
        print("Ma tui mau khong duoc de trong!")
        return

    idx = find_blood_index(inv, code)

    if idx == -1:
        print(f"Loi: Khong tim thay tui mau {code.strip().upper()}!")
        return

    removed = inv.pop(idx)
    print(f"Thanh cong: Da xuat tui mau {removed.split('-')[0]} khoi kho!")


def main():
    while True:
        print("\n===== RIKKEI BLOOD BANK =====")
        print("1. Xem kho mau")
        print("2. Nhap tui mau")
        print("3. Gia han / sua ngay het han")
        print("4. Xuat / huy tui mau")
        print("5. Thoat")

        choice = input("Chon (1-5): ").strip()

        match choice:
            case "1":
                display_inventory(blood_inventory)
            case "2":
                add_blood_bag(blood_inventory)
            case "3":
                update_expiry(blood_inventory)
            case "4":
                remove_blood_bag(blood_inventory)
            case "5":
                print("Cam on bac si da su dung he thong. Hen gap lai!")
                break
            case _:
                print("Lua chon khong hop le, vui long nhap so tu 1-5!")


main()