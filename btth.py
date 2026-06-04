# Khởi tạo dữ liệu mẫu ban đầu (Mock Data) theo đúng yêu cầu đề bài
blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]

#  chekc máu trong kho
def find_blood_bag_index(inventory, bag_id):
    cleaned_id = bag_id.strip().upper()
    return next((index for index, item in enumerate(inventory) if item.split("-")[0] == cleaned_id), -1)

#  hiển thi danh sách máu tròn kho
def display_inventory(inventory):
    print("\n--------- DANH SÁCH KHO MÁU --------------")
    if not inventory:
        print("Kho máu hiện chưa có túi máu nào.")
        return
        
    print(f"{'Mã Túi':<8} | {'Người Hiến':<16} | {'Nhóm Máu':<8} | {'Thể Tích':<8} | {'Ngày Hết Hạn'}")
    print("-" * 60)
    
    total_volume = 0
    for item in inventory:
        info = item.split("-")
        total_volume += int(info[3])
        
        print(f"{info[0]:<8} | {info[1]:<16} | {info[2]:<8} | {info[3]:<4} ml  | {info[4]}")
        
    print("-" * 60)
    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")

# thêm máu vào kho
def add_blood_bag(inventory):
    print("\n--- NHẬP TÚI MÁU MỚI ---")
    
    raw_id = input("Nhập mã túi máu mới: ").strip()
    final_id = raw_id.upper()
    if not final_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return
    if find_blood_bag_index(inventory, final_id) != -1:
        print(f"\nLỗi: Mã túi máu {final_id} đã tồn tại! Vui lòng nhập mã khác.")
        return
    #  chuẩn háo tên người hiến
    raw_name = input("Nhập tên người hiến: ")
    cleaned_name = " ".join(raw_name.strip().split())
    if not cleaned_name:
        print("\nLỗi: Tên người hiến không được để trống!")
        return
    final_name = cleaned_name.title()
    
    # chuẩn háo nhóm máu
    final_type = input("Nhập nhóm máu: ").strip().upper()
   
    if not final_type:
        print("\nLỗi: Nhóm máu không được để trống!")
        return
    # cuẩn hóa thể tích 
    raw_volume = input("Nhập thể tích (ml): ")
    if not raw_volume.isdigit():
        print("\nLỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return
    
    final_volume = int(raw_volume)
    if final_volume <= 0:
        print("\nLỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return
    final_volume = str(final_volume)
    
    # Nhập Ngày hết hạn
    final_expiry = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()
    if not final_expiry:
        print("\nLỗi: Ngày hết hạn không được để trống!")
        return
    # nối dữ liệu
    new_bag = "-".join([final_id, final_name, final_type, final_volume, final_expiry])
    inventory.append(new_bag)
    
    print(f"\nThành công: Đã nhập túi máu {final_id} vào kho!")
    print("\nSau khi chuẩn hóa, dữ liệu được lưu vào list là:")
    print(new_bag)

# sửa ngày hết hạn
def update_expiry(inventory):
    print("\n--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")
    final_id = input("Nhập mã túi máu cần cập nhật: ").strip().upper()
    if not final_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return
        #  vị trí tìm thấy mã
    index = find_blood_bag_index(inventory, final_id)
    if index == -1:
        print(f"\nLỗi: Không tìm thấy túi máu {final_id} trong kho!")
        return
        
    new_expiry = input("Nhập ngày hết hạn mới: ").strip()
    if not new_expiry:
        print("\nLỗi: Ngày hết hạn mới không được để trống!")
        return
    #  tách chuỗi và gán lại ngày hết hạn
    info = inventory[index].split("-") 
    info[4] = new_expiry             
    inventory[index] = "-".join(info)
    
    print(f"\nThành công: Đã cập nhật ngày hết hạn cho túi máu {final_id}!")


# xuất or hủy túi máu
def remove_blood_bag(inventory):
    print("\n--- XUẤT / HỦY TÚI MÁU ---")
    final_id = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()
    
    if not final_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return
        
    index = find_blood_bag_index(inventory, final_id)
    if index == -1:
        print(f"\nLỗi: Không tìm thấy túi máu {final_id} trong kho!")
        return
        
    inventory.pop(index)
    print(f"\nThành công: Đã xuất túi máu {final_id} khỏi kho!")



while True:
    print("\n=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===")
    print("1. Xem danh sách túi máu trong kho")
    print("2. Nhập túi máu mới")
    print("3. Gia hạn / Sửa ngày hết hạn")
    print("4. Xuất / Hủy túi máu")
    print("5. Thoát chương trình")
    print("========================================")
    
    choice = input("Chọn chức năng (1-5): ").strip()
    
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
            print("\nCảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
            break
        case _:  
            print("\nLựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")

