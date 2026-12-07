b = int(input("sumanin kirting  "))
 

k = b // 100000
q = b % 100000

u = q // 50000
uq = q % 50000

ki = uq // 20000
kq = uq % 20000

z = kq // 10000
zq = kq % 10000

d = zq // 1000



print(f"100.000 sum likdan {k} ta,")
print(f" 50.000 sum likdan {u}ta ,")
print(f"20.000 sum likdan {ki}ta,") 
print(f"10.000 sum likdan {z}ta,")
print(f"1.000 sum likdam {d}ta ")


