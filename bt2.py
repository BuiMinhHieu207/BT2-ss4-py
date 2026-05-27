total = 0
num_day = 8

for i in range(1,8):
 revenue = int(input(f"Nhập doanh thu {i}:"))
 total = total + revenue 
 if (revenue >=5000000):
    count = + 1
print("Tổng doang thu :",total)
print("Doanh thu trung bình :",total / num_day)
print("Số ngày có doanh thu trên 5000000 :",count)



