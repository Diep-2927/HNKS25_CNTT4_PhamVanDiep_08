def phan_loai(list):
    if list < 0:
        return ("Tiết kiệm")
    elif list < 2:
        return ("Tiêu chuẩn")
    elif list < 8:
        return ("Tiêu hao cao")
    else:
        return ("Quá tải")
    
def hien_thi_danh_sach(list):
    if not list:
        print("Danh sach hien dang trong!!!")
        return
    
    print(f"{'Mã XE':<5} | {'Tài xế':<10} | {'Định mức':<10} | {'Số km chạy':<10} | {'Nhiên liệu tiêu thụ':<20} | {'Chênh lệch':<10} | {'Trạng thái hiệu suất'}")
    for xe in list:
        print(f"{xe['ma']:<5} | {xe['ten_tai_xe']:<10} | {xe['dinh_muc']:<10} | {xe['tong_so_km']:<10} | {xe['nhien_lieu']:<20} | {xe['chi_so']:<10} | {xe['trang_thai']:<10}")
        
def them_xe(list):
    ma_xe = input("Nhap ma xe moi: ").strip().upper()
    if not ma_xe:
        print("Ma xe khong duoc trong!!!")
        return
    for xe in list:
        if xe['ma'] == ma_xe:
            print("Ma xe nay da ton tai vui long nhap ma khac!!")
            return
    
    ten_tai = input("Nhap vao ten tai xe moi: ").strip().title()
    if not ten_tai:
        print("Ma xe khong duoc trong!!!")
        return
    
    try:
        dinh_muc_ly_thuyet = int(input("Nhap vao dinh muc ly thuyet moi: ").strip())
        if dinh_muc_ly_thuyet <= 0:
            print("Định mức lý thuyết phải là số thực hoặc số nguyên lớn hơn 0")
    except:
        print("Dinh muc ly thuyet khong hop le!!!")
        return
    
    try:
        so_km_ban_dau = int(input("Nhap vao so km ban dau moi: ").strip())
        if so_km_ban_dau < 0:
            print("Tổng số km đã di chuyển phải là các số lớn hơn hoặc bằng 0")
    except:
        print("Tổng số km đã di chuyển khong hop le!!!")
        return
    
    try:
        nhien_lieu_tieu_thu = int(input("Nhap vao so nhien lieu tieu thu thuc te: ").strip())
        if nhien_lieu_tieu_thu < 0:
            print("Tổng số nhiên liệu tiêu thụ thực tế phải là các số lớn hơn hoặc bằng 0")
    except:
        print("Tổng số nhiên liệu tiêu thụ thực tế khong hop le!!!")
        return
    
    tieu_thu_ly_thuyet = (so_km_ban_dau * dinh_muc_ly_thuyet) / 100
    chi_so_chech_lech = nhien_lieu_tieu_thu - tieu_thu_ly_thuyet

    list.append({
        "ma": ma_xe,
        "ten_tai_xe": ten_tai,
        "dinh_muc": dinh_muc_ly_thuyet,
        "tong_so_km": so_km_ban_dau,
        "nhien_lieu": nhien_lieu_tieu_thu,
        "chi_so": chi_so_chech_lech,
        "trang_thai": phan_loai(chi_so_chech_lech)
    })
    print("Them xe thanh cong!!!")

def cap_nhap_xe(list):
    if not list:
        print("Danh sach hien dang trong!!!")
        return
    
    ma_xe = input("Nhap vao ma xe can cap nhap: ").strip().upper()
    if not ma_xe:
        print("Ma xe khong duoc trong!!!")
        return
    
    check = None
    for xe in list:
        if xe['ma'] == ma_xe:
            check = xe
            break
    
    if check is None:
        print(f"Ma {ma_xe} khong ton tai trong danh sach!")
        return
    
    try:
        dinh_muc_ly_thuyet = int(input("Nhap vao dinh muc ly thuyet moi: ").strip())
        if dinh_muc_ly_thuyet <= 0:
            print("Định mức lý thuyết phải là số thực hoặc số nguyên lớn hơn 0")
    except:
        print("Dinh muc ly thuyet khong hop le!!!")
        return
    
    try:
        so_km_ban_dau = int(input("Nhap vao so km ban dau moi: ").strip())
        if so_km_ban_dau < 0:
            print("Tổng số km đã di chuyển phải là các số lớn hơn hoặc bằng 0")
    except:
        print("Tổng số km đã di chuyển khong hop le!!!")
        return
    
    try:
        nhien_lieu_tieu_thu = int(input("Nhap vao so nhien lieu tieu thu thuc te: ").strip())
        if nhien_lieu_tieu_thu < 0:
            print("Tổng số nhiên liệu tiêu thụ thực tế phải là các số lớn hơn hoặc bằng 0")
    except:
        print("Tổng số nhiên liệu tiêu thụ thực tế khong hop le!!!")
        return
    
    tieu_thu_ly_thuyet = (so_km_ban_dau * dinh_muc_ly_thuyet) / 100
    chi_so_chech_lech = nhien_lieu_tieu_thu - tieu_thu_ly_thuyet

    check["dinh_muc"] = dinh_muc_ly_thuyet
    check["tong_so_km"] = so_km_ban_dau
    check["nhien_lieu"] = nhien_lieu_tieu_thu
    check["chi_so"] = chi_so_chech_lech
    check["trang_thai"] = phan_loai(chi_so_chech_lech)
    print(f"Cap nhap thanh cong xe co ma {ma_xe}!")

def xoa_xe(list):
    if not list:
        print("Danh sach hien dang trong!!!")
        return
    
    ma_xe = input("Nhap vao ma xe can xoa: ").strip().upper()
    if not ma_xe:
        print("Ma xe khong duoc trong!!!")
        return
    
    check = None
    for xe in list:
        if xe['ma'] == ma_xe:
            check = xe
            break

    if check is None:
        print(f"Khong tim thay xe nao co ma {ma_xe}!!!")
        return
    
    xac_nhan = input(f"Ban thuc su muon xoa xe co ma {ma_xe} (y/n): ").strip().lower()
    if xac_nhan == 'y':
        list.remove(check)
        print("Xoa thanh cong!!!")
    else:
        print("Da hoan tac nghiep vu!!!")

def tim_kiem_xe(list):
    if not list:
        print("Danh sach hien dang trong!!!")
        return
    
    key = input("Nhap vao ma xe hoac ten tai xe cua xe can tim: ").strip().upper()
    if not key:
        print("Neu ban de trong se khong tim duoc!!!")
        return
    
    check = False
    for xe in list:
        if xe["ma"] == key or key in xe["ten_tai_xe"].upper():
            print(f"'Mã XE': {xe['ma']} | 'Tài xế': {xe['ten_tai_xe']} | 'Định mức': {xe['dinh_muc']} | 'Số km chạy': {xe['tong_so_km']} | 'Nhiên liệu tiêu thụ': {xe['nhien_lieu']} | 'Chênh lệch': {xe['chi_so']} | 'Trạng thái hiệu suất': {xe['trang_thai']}")
            check = True
    
    if not check:
        print(f"Khong tim thay ma xe hoac ten tai xe co ky tu {key}!!!")
        return 

def thong_ke(list):
    if not list:
        print("Danh sach hien dang trong!!!")
        return
    
    tk = 0
    tc = 0
    thc = 0
    qt = 0
    for xe in list:
        if xe['trang_thai'] == "Tiết kiệm":
            tk += 1
        elif xe['trang_thai'] == "Tiêu chuẩn":
            tc += 1
        elif xe['trang_thai'] == "Tiêu hao cao":
            thc += 1
        elif xe['trang_thai'] == "Quá tải":
            qt += 1
    
    print(f"So luong xe thuoc nhom tiet kiem la: {tk}")
    print(f"So luong xe thuoc nhom tieu chuan la: {tc}")
    print(f"So luong xe thuoc nhom tiet tieu hao cao la: {thc}")
    print(f"So luong xe thuoc nhom qua tai la: {qt}")


def main():
    danh_sach_xe = [
        {"ma": "XE001", "ten_tai_xe": "Tai A", "dinh_muc": 12, "tong_so_km": 500, "nhien_lieu": 65, "chi_so": 5.0, "trang_thai": "Tiêu hao cao"},
        {"ma": "XE001", "ten_tai_xe": "Tai B", "dinh_muc": 12, "tong_so_km": 500, "nhien_lieu": 65, "chi_so": 5.0, "trang_thai": "Tiêu hao cao"}
    ]
    
    while True:
        print("""
1.Hiển thị danh sách đội xe
2.Bổ sung xe mới vào đội
3.Cập nhật nhật ký hành trình
4.Xóa xe khỏi đội quản lý
5.Tìm kiếm phương tiện
6.Thống kê hiệu suất hạm đội
7.Phân loại hiệu suất tự động
8.Thoát chương trình
""")
        choice = input("Nhap vao lua chon cua ban(1-8): ").strip()
        match choice:
            case "1":
                hien_thi_danh_sach(danh_sach_xe)
            case "2":
                them_xe(danh_sach_xe)
            case "3":
                cap_nhap_xe(danh_sach_xe)
            case "4":
                xoa_xe(danh_sach_xe)
            case "5":
                tim_kiem_xe(danh_sach_xe)
            case "6":
                thong_ke(danh_sach_xe)
            case "8":
                print("Tam biet!!!")
                break
            case _:
                print("Lua chon khong hop le vui long chon tu 1 den 8!")

main()