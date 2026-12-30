dong = "101,Vòng tay,89000"
ma, ten, gia = dong.split(",")
print(f"Mã {ma}: {ten}, giá {int(gia)} đồng, giảm 10% còn {round(int(gia) * 0.9)} đồng")