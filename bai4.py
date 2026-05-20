so_bi_mat = 79
doan_dung = False

print("===== TRÒ CHƠI ĐOÁN SỐ MAY MẮN =====")

for i in range(1, 6):
    du_doan = int(input(f"Lượt {i} - Nhập số dự đoán: "))

    if du_doan == so_bi_mat:
        print("Chúc mừng bạn đã trúng thưởng quà đặc biệt!")
        doan_dung = True
        break

    elif du_doan > so_bi_mat:
        print("Số bạn nhập lớn hơn mã số may mắn.")

    else:
        print("Số bạn nhập nhỏ hơn mã số may mắn.")

if doan_dung == False:
    print("Bạn đã hết lượt chơi. Chúc may mắn lần sau!")