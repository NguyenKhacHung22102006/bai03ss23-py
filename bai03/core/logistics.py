import math

def show_flight_logistics(flights):
    print("----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----")
    
    for idx, flight in enumerate(flights, start=1):
        passengers = flight["passengers"]
        water_blocks = math.ceil(passengers / 10)

        print(f"{idx}. Mã: {flight['flight_id']} | "
              f"Khởi hành: {flight['depart_time']} | "
              f"Số khách: {passengers} | "
              f"Dự phòng: {water_blocks} thùng nước.")