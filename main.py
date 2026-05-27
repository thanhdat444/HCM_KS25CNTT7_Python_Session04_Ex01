total_money = int(input("Nhập tổng tiền hóa đơn ban đầu: "))

discount = 0

print("-- HÓA ĐƠN THANH TOÁN RIKKEI STORE --")

if (total_money >= 500000):
    discount_money = total_money * 0.9
    discount = total_money - discount_money
else:
    discount_money = total_money

print("Số tiền được giảm giá:", discount, "VND")
print("Tổng tiền khách phải trả:", discount_money, "VND")