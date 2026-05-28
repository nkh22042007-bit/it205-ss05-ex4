while True :
    sl = int(input("mời nhập số lượng "))
    if sl < 0 : 
        print('số lượng phòng học không hợp lệ')
        continue
    row = int(input("mời nhập số hàng ghế "))
    col = int(input("mời nhập số ghế trên hàng "))
    if row < 0 or col < 0: 
        print('Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này')
        continue
    elif row > 10 or col > 10:
        print("Phòng quá lớn. Dừng nhập dữ liệu")
        continue
    break

for i in range(row):
    print("*" * col)
