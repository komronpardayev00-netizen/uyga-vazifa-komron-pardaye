a = int(input("soni kirting "))

s = a// 3600 
q = a % 3600 
d = q // 60
se = q % 60

print(f"{s} soat ,   {d}  daqiqa, {se} sekund")
