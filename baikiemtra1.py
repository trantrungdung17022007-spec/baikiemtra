""" Câu 1 """
price = float(input("nhập đơn giá sản phẩm"))
quantity= int(input("Nhập số lượng mua"))
total = price * quantity 
if total >= 1000000:
    discount = total * 0,1
    total = discount 

    print("Được giảm giá 10%")
else:
    print("Không được giảm giá")

    print("In ra số tiền cần thanh toán", total)



""" Câu 2 """
mat_khau_dung = "123456"
so_lan_thu = 0

while so_lan_thu < 3:
    mat_khau = input("Nhập mật khẩu: ")
    
    if mat_khau == mat_khau_dung:
        print("Đăng nhập thành công!")
        break
    else:
        so_lan_thu += 1
        print("Mật khẩu sai, vui lòng nhập lại!")

if so_lan_thu == 3:
    print("Tài khoản đã bị khóa!")

    """ Câu 3 """

Tong_so_luong = 0 
Tong_san_pham 


