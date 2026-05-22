
tongSoHangLoi =0


while True :
    soLuongHangLoi = int(input("Nhập số lượng hàng lỗi:"))
    if soLuongHangLoi == -1 :
          print("Chương trình hiểu là đã thống kê xong, kết thúc vòng lặp bằng lệnh")
          break
    else :
        tongSoHangLoi = tongSoHangLoi + soLuongHangLoi

print(f"Tổng số hàng lỗi thu hồi trong ngày là:{tongSoHangLoi}")
