# main.py
import myfunc  # นำเข้า myfunc.py

# รับค่าจากผู้ใช้
a = float(input("กรุณากรอกค่า A: "))
b = float(input("กรุณากรอกค่า B: "))

# เรียกใช้ฟังก์ชันจาก myfunc.py
result = myfunc.add_numbers(a, b)

# แสดงผลลัพธ์
print(f"ผลลัพธ์ของ {a} + {b} คือ {result}")
