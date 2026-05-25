#input dữ liệu gốc gồm:họ tên nhân viên,id nhân viên,phòng ban,số điện thoại
raw_data_1 = 'eMP-001; nguyen van a ;0987654321; sale '
raw_data_2 = 'Emp-002; Tran Thi B; 0912345678 ; mkt '
raw_data_3 = 'EMP-003 ; le van c ;0988abc123 ; IT'
data_part_1 = raw_data_1.split(";")
data_part_2 = raw_data_2.split(";")
data_part_3 = raw_data_3.split(";")

while True:
    print('=========Hệ thống quản lý nhân sự============')
    print('1.Hiển thị chuỗi dữ liệu gốc')
    print('2.Chuẩn hóa dữ liệu và in báo cáo')
    print('3.Tìm kiếm nhân viên theo mã Id')
    print('4.Thoát chương trình')
    Choose = int(input('Nhập lựa chọn của bạn: '))
    match Choose:
        case 1:
            print(raw_data_1)
            print(raw_data_2)
            print(raw_data_3)
        case 2:
                print('====Phiếu đã chuẩn hóa=====')
                print('ID: ',data_part_1[0])
                print('Họ và tên: ',data_part_1[1].title())
                print('Phòng ban: ',data_part_1[3].upper())
                if data_part_1[2].isdigit():
                    print('Số điện thoại: ',data_part_1[2].replace(data_part_1[2],f'******{data_part_1[2][7:]}'))
                else:
                    print('Số điện thoại: Invalid Format')
                print('====Phiếu đã chuẩn hóa=====')
                print('ID: ',data_part_2[0])
                print('Họ và tên: ',data_part_2[1].title())
                print('Phòng ban: ',data_part_2[3].upper())
                if data_part_2[2].isdigit():
                    print('Số điện thoại: ',data_part_2[2].replace(data_part_2[2],f'******{data_part_2[2][7:]}'))
                else:
                    print('Số điện thoại: Invalid Format')
                print('====Phiếu đã chuẩn hóa=====')
                print('ID: ',data_part_3[0])
                print('Họ và tên: ',data_part_3[1].title())
                print('Phòng ban: ',data_part_3[3].upper())
                if data_part_3[2].isdigit():
                    print('Số điện thoại: ',data_part_3[2].replace(data_part_3[2],f'******{data_part_3[2][7:]}'))
                else:
                    print('Số điện thoại: Invalid Format')
        case 3:
            find_staff_by_ID = input('Nhập mã nhân viên: ')
            if find_staff_by_ID.upper() == data_part_1[0][0:8].upper():
                print('ID: ',data_part_1[0])
                print('Họ và tên: ',data_part_1[1].title())
                print('Phòng ban: ',data_part_1[3].upper())
                if data_part_1[2].isdigit():
                    print('Số điện thoại: ',data_part_1[2].replace(data_part_1[2],f'******{data_part_1[2][7:]}'))
                else:
                    print('Số điện thoại: Invalid Format')
            elif find_staff_by_ID.upper() == data_part_2[0][0:8].upper():
                print('ID: ',data_part_2[0])
                print('Họ và tên: ',data_part_2[1].title())
                print('Phòng ban: ',data_part_2[3].upper())
                if data_part_2[2].isdigit():
                    print('Số điện thoại: ',data_part_2[2].replace(data_part_2[2],f'******{data_part_2[2][7:]}'))
                else:
                    print('Số điện thoại: Invalid Format')
            elif find_staff_by_ID.upper() == data_part_3[0][0:8].upper():
                print('ID: ',data_part_3[0])
                print('Họ và tên: ',data_part_3[1].title())
                print('Phòng ban: ',data_part_3[3].upper())
                if data_part_3[2].isdigit():
                    print('Số điện thoại: ',data_part_3[2].replace(data_part_3[2],f'******{data_part_3[2][7:]}'))
                else:
                    print('Số điện thoại: Invalid Format')
            else:
                print('Không tìm thấy nhân viên')
        case 4:
            break
            