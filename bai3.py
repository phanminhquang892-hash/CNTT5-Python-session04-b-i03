bill_count = int(input("Nhập số lượng hóa đơn trong ca: "))

value_bill = int(input("Nhập giá trị hóa đơn thứ 1: "))

max = value_bill
min = value_bill

for bill in range(2, bill_count + 1):

    current_bill = int(input(f"Nhập giá trị hóa đơn thứ {bill}: "))

    if current_bill > max:
        max = current_bill
        
    if current_bill < min:
        min = current_bill


print("\n--- KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE ---")
print(f"Hóa đơn có giá trị cao nhất: {max} VND")
print(f"Hóa đơn có giá trị thấp nhất: {min} VND")