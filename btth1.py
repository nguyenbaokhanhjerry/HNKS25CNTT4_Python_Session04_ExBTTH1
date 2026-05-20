money = int(input("Nhập tổng số tiền: "))
if money > 500000:
    discount_amount = money * 0.1
    print("Số tiền được giảm giá: ", "VNĐ", discount_amount)
else:
    print("Không được giảm giá")
total_money = money - discount_amount
print("Tổng số tiền sau khi giảm giá: ", "VNĐ", total_money)