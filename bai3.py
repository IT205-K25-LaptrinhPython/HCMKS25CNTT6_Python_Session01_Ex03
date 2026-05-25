# *Phân tích Input/Output:
# Input: Hệ thống nhận vào 3 chuỗi ký tự từ người dùng:
# Họ và tên bệnh nhân.
# Mã bệnh án.
# Khoa/Phòng khám chỉ định.
# Output: Một dòng thông báo được định dạng chính xác theo cấu trúc:
# Bệnh nhân: [Họ tên] - Mã BA: [Mã bệnh án] - Chuyển tới: [Khoa/Phòng khám]
# *Đề xuất giải pháp & Thuật toán:
# Dùng hàm input() để lấy dữ liệu từ giao diện dòng lệnh và lưu vào 3 biến tương ứng:
# name_patient, id_patient, designated_clinic.
# Sử dụng hàm print() với các đối số được phân tách bằng dấu phẩy "," 
# Trong Python, khi truyền nhiều đối số vào print() cách nhau bởi dấu phẩy, 
# mặc định hệ thống sẽ tự động ghép chúng lại và chèn một khoảng trắng (space) ở giữa, 
# vừa khít với cấu trúc khoảng trắng của đề bài yêu cầu.
# *Thiết kế thuật toán:
# Bước 1: Hiển thị thông báo yêu cầu người dùng nhập "Họ và tên bệnh nhân". 
# Đọc dữ liệu người dùng nhập từ bàn phím và lưu vào biến name_patient.
# Bước 2: Hiển thị thông báo yêu cầu người dùng nhập "Mã bệnh án". Đọc 
# dữ liệu người dùng nhập và lưu vào biến id_patient.
# Bước 3: Hiển thị thông báo yêu cầu người dùng nhập 
# "Khoa/Phòng khám chỉ định". Đọc dữ liệu người dùng nhập và lưu vào biến designated_clinic.
# Bước 4: Ghép nối các chuỗi văn bản cố định ("Bệnh nhân: ", " - Mã BA: ", " - Chuyển tới: ") 
# với giá trị đang lưu trong 3 biến name_patient, id_patient, và designated_clinic.
# Bước 5: In chuỗi kết quả vừa được ghép nối ở Bước 4 ra màn hình để hiển thị 
# Phiếu khám bệnh điện tử hoàn chỉnh. Kết thúc thuật toán.


name_patient = input('Họ và tên bệnh nhân: ')
id_patient = input('Mã bện nhân: ')
designated_clinic = input('Khoa/Phòng khám chỉ định: ')
print('Bệnh nhân:',name_patient,'-','Mã BA:',id_patient,'-','Chuyển tới;',designated_clinic)