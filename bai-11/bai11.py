don = " Nhan bac, Vong tay ,Bong tai "
ds = don.split(",")
ds = [x.strip() for x in ds]
print(ds)
ds.append("Lac chan")
ds.remove("Vong tay")
print(ds)
ds.sort()
print(ds)
print(ds[0], len(ds))
gia = [89000, 59000, 179000]
print(max(gia), min(gia), sum(gia))