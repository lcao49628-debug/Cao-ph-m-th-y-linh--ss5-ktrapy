print("---NHẬP THÔNG TIN---")

soLuongTonKho = int(input("Số lượng tồn kho :"))

if soLuongTonKho >= 50 :
    print("Tình trạng: Hàng đầy kho")
elif soLuongTonKho >= 10 and soLuongTonKho < 50 :
    print("Tình trạng: Mức an toàn")
else:
    print("Sắp hết hàng, cần báo cáo nhập thêm")