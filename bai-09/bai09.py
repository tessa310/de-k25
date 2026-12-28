don = " Nhan bac, Vong tay ,Bong tai"
ds = don.split(",")
print(ds)
print(len(ds))
print(ds[1].strip())
ten_khach = "  nguyen thi lan "
print(ten_khach.strip().title())
print(" | ".join(ds))