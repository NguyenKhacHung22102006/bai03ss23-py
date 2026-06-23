import os

def create_log_folder():
    print("----- KHỞI TẠO THƯ MỤC HỆ THỐNG -----")

    folder = "aviation_logs"

    if not os.path.exists(folder):
        print("[SYSTEM] Thư mục 'aviation_logs' chưa tồn tại. Đang tiến hành khởi tạo...")
        os.mkdir(folder)
        print("[SYSTEM] Tạo thư mục thành công!")
    else:
        print("[SYSTEM] Thư mục đã tồn tại, bỏ qua bước khởi tạo.")