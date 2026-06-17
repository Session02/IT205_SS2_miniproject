import logging
logging.basicConfig(
    filename="log_energy.log",
    filemode="a",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def show_list(devices):
    if len(devices) == 0:
        print ("Hệ thống hiện chưa có thiết bị giám sát nào!")
    else:
        print ()
        print ("===== DANH SÁCH THIẾT BỊ GIÁM SÁT =====")
        print ("="*116)
        for i, value in enumerate(devices, start=1):
            print (f"{i}. Mã thiết bị: {value.get('id'):<5} | Vị trí: {value.get('location'):<18} | Chỉ số cũ: {value.get('old_index'):<5} | Chỉ số mới: {value.get('new_index'):<5} | Trạng thái: {value.get('status'):<10} |")
            print ("-"*116)

def check_space(prompt):
    while True:
        value = input (prompt)
        if len(value.strip()) == 0:
            print ("Dữ liệu đầu vào không được để trống!")
        else:
            return value

def change_into_int(prompt):
    while True:
        try:
            value = int(check_space(prompt))
            if value <= 0:
                print ("Dữ liệu đầu vào phải lớn hơn 0!")
            else:
                return value
        except ValueError:
            print ("Dữ liệu đầu vào không được nhập chữ và không được chứa ký tự!")


def update_index(devices):
    if len(devices) == 0:
        print ("Hệ thống hiện chưa có thiết bị giám sát nào!")
    else:
        print ()
        print ("===== CẬP NHẬT CHỈ SỐ ĐIỆN =====")
        flag = False
        id_update = check_space("Nhập mã thiết bị: ")
        for value in devices:
            if id_update.strip().upper() == value.get('id'):
                flag = True
                value['old_index'] = change_into_int("Nhập chỉ số cũ: ")
                while True:
                    value['new_index'] = change_into_int("Nhập chỉ số mới: ")
                    if value.get('new_index') < value.get('old_index'):
                        print ("[Lỗi] (ERR-E02): Số liệu lỗi! Chỉ số mới không được nhỏ hơn chỉ số cũ!")
                    else:
                        break
                print (f"[Thành công]: Thiết bị {value.get('id')} đã được cập nhật số liệu mới.")
                break
        if flag == False:
            print ("[LỖI] (ERR-01): Mã thiết bị này không tồn tại trong danh sách hệ thống!")

def search_device(devices):
    if len(devices) == 0:
        print ("Hệ thống hiện chưa có thiết bị giám sát nào!")
    else:
        print ()
        print ("===== KÍCH HOẠT TRẠNG THÁI CẢNH BÁO =====")
        flag = False
        id_find = check_space("Nhập mã thiết bị cần duyệt: ")
        for value in devices:
            if id_find.strip().upper() == value.get('id'):
                flag = True
                energy = value['new_index'] - value['old_index']
                print (f"Tìm thấy thiết bị tại: {value.get('location')} (Lượng tiêu thụ: {energy} kWh).")
                if energy > 5000 and value.get('status') == "Normal":
                    value['status'] = "Overload"
                    logging.warning(f"Thiết bị {value.get('id')} đã vượt ngưỡng thiết bị an toàn, chuyển sang OVERLOAD!")
                elif energy > 5000 and value.get('status') == "Overload":
                    print ("[Lỗi] (ERR-E04): Thao tác bị hủy! Thiết bị này đã được kích hoạt trạng thái OVERLOAD từ trước!")
                break
        if flag == False:
            print ("[LỖI] (ERR-01): Mã thiết bị này không tồn tại trong danh sách hệ thống!")


def caculate_money(devices):
    if len(devices) == 0:
        print ("Hệ thống hiện chưa có thiết bị giám sát nào!")
    else:
        total = 0
        energy = 0
        for value in devices:
            energy += (value['new_index'] - value['old_index']) 
        money = energy * 3000
        if energy >= 50000:
            rate = 0.03
            total = money * (1 - rate)
        else:
            rate = 0
            total = money
        print ("===== BÁO CÁO TÀI CHÍNH NĂNG LƯỢNG =====")
        print (f"+ TỔng lượng điện tiêu thụ thực tế: {energy} kWh")
        print (f"+ Tỷ lệ chiết khấu áp dụng từ nhà nước: {int(rate*100)}%")
        print (f"+ Tổng chi phí năng lượng phải trả sau chiết khấu: {int(total):,} VND")

def main():
    devices = [

        {'id': 'M01', 'location': 'Mechanical Shop A', 'old_index': 1200, 'new_index': 9500, 'status': 'Normal'},

        {'id': 'M02', 'location': 'Assembly Line B', 'old_index': 2300, 'new_index': 9000, 'status': 'Overload'}

    ]
    while True:
        print ("""
=== SMART ENERGY MONITOR - PHÒNG CƠ ĐIỆN ===
1. XEM DANH SÁCH THIẾT BỊ
2. CẬP NHẬT CHỈ SỐ ĐIỆN TIÊU THỤ
3. KÍCH HOẠT TRẠNG THÁI CẢNH BÁO QUÁ TẢI
4. TÍNH TỔNG LƯỢNG ĐIỆN VÀ CHI PHÍ NĂNG LƯỢNG
5. THOÁT CHƯƠNG TRÌNH
=============================================""")

        choice = input("Mời bạn nhập chức năng (1-5): ")
        match choice:
            case "1":
                show_list(devices)
                print ()
            case "2":
                update_index(devices)
            case "3":
                search_device(devices)
            case "4":
                caculate_money(devices)
            case "5":
                print ("Thoát chương trình!")
                break
            case _:
                print ("Lựa chọn không hợp lệ!")


main()