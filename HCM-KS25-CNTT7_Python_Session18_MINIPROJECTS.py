orders = [

    {'id': 'HD01', 'name': 'Dai ly Hoang Long', 'price': 45000000, 'status': 'Paid'},

    {'id': 'HD02', 'name': 'Tap hoa Minh Thu', 'price': 15000000, 'status': 'Unpaid'}

]

# chức năng 1:
def display_order():
    if len(orders) == 0:
        print('Danh sách rỗng!')
    print('--- Danh sách đơn hàng đại lý ---')
    print('Mã đơn | Tên đại lý                | Giá Trị (VNĐ)   | Trạng thái ')
    print('------------------------------------------------------------------')
    for i in range(len(orders)):
        print(f' {orders[i]['id']:<5} |  {orders[i]['name']:<24} | {orders[i]['price']:<15} | {orders[i]['status']:<5}')


# chức năng 2:
# Yêu cầu: Thu thập Mã đơn hàng, Tên đại lý, Giá trị đơn hàng từ bàn phím.
#  Mặc định gán trạng thái ban đầu khi tạo là Unpaid. 
# Bắt buộc kiểm tra trùng mã đơn hàng (nếu trùng mã đã có, báo lỗi ERR-01 và hủy thao tác).

def add_order():
    while True:
        new_id_order = input('Nhập mã đơn hàng mới: ').upper().strip()
        if new_id_order == "":
            print('Không được rỗng!')
            continue
        is_found = True
        for i in range(len(orders)):
            if new_id_order == orders[i]['id']:
                is_found = False
                break
        if is_found == False:
            print('Mã đơn hàng bị trùng!')
            continue
        break


    add_name = input('Nhập tên đại lý: ')
    while True:
        add_price = input('Nhập giá trị đơn hàng: ')
        try:
            add_price = int(add_price)
            if add_price < 0:
                print('Đơn giá không được âm!')
                continue
        except ValueError:
            print('Đơn giá phải là số nguyên!')
            continue
        break

    new_order = {
        "id": new_id_order,
        "name": add_name,
        "price": add_price,
        "status": "Unpaid"
    }
    orders.append(new_order)



# Chức năng 3
# Yêu cầu: Nhập mã đơn hàng cần cập nhật từ bàn phím. Thực hiện tìm kiếm trong danh sách:
# Nếu không tìm thấy mã đơn hàng, báo lỗi ERR-03.
# Nếu tìm thấy và đơn hàng đang ở trạng thái Unpaid, chuyển sang Paid và thông báo thành công.
# Nếu đơn hàng tìm thấy đã ở trạng thái Paid từ trước, báo lỗi ERR-04

def update_order():
    while True:
        input_id = input('Nhập mã đơn hàng cần cập nhật: ').upper().strip()
        if input_id == "":
            print('Không được rỗng!')
            continue

        is_found = True
        for i in range(len(orders)):
            if input_id == orders[i]['id']:
                is_found = False
                if orders[i]['status'] == 'Unpaid':
                    orders[i]['status'] = 'Paid'
                    print('Đã chuyển trạng thái thành công')
                    
                else:
                    print("đơn hàng tìm thấy đã ở trạng thái Paid từ trước")
                break

        if is_found:
            print('Không tìm thấy mã đơn hàng cần cập nhật!')
            continue
        break


# Chức năng 4
# Yêu cầu: Hàm tính toán thực hiện lọc ra các đơn hàng có trạng thái Paid để cộng dồn tổng doanh thu thực tế.
#  Áp dụng quy tắc chiết khấu đơn hàng: 
# Nếu doanh thu thực tế đạt từ 100,000,000 VND trở lên 
# thì chiết khấu 5%, ngược lại dưới mốc này thì chiết khấu 0%.
#  Hàm trả về bộ dữ liệu, 
# nơi gọi hàm tiếp nhận kết quả này và hiển thị ra màn hình.


# Chức năng 4
def calculator_orders():
    total = 0

    # Cộng các đơn hàng đã thanh toán
    for i in range(len(orders)):
        if orders[i]["status"] == "Paid":
            total += orders[i]["price"]

    # Tính chiết khấu
    if total >= 100000000:
        discount = total * 5 / 100
    else:
        discount = 0

    return total, discount

def main():
    while True:
        title = f' QUẢN LÝ ĐƠN HÀNG '.center(50, '=')
        choice = input(f"""
{title}
1. Xem danh sách đơn hàng hiện có
2. Tạo mới đơn hàng đại lý
3. Cập nhật trạng thái thanh toán
4. Tính tổng doanh thu & Chiết khấu
5. Thoát chương trình                       
Chọn chức năng (1-5):  """)
        match choice:
            case "1":
                display_order()
            case "2":
                add_order()
            case "3":
                update_order()
            case "4":
                total, discount = calculator_orders()

                print("------ THỐNG KÊ DOANH THU ------")
                print(f"Tổng doanh thu thực tế: {total} VNĐ")
                print(f"Chiết khấu: {discount} VNĐ")
                print(f"Doanh thu sau chiết khấu: {total - discount} VNĐ")
            case "5":
                print('Cảm ơn bạn đã sử dụng tính năng!')
                break
            case _:
                print('Lựa chọn không hợp lệ vui lòng chọn lại!')

main()