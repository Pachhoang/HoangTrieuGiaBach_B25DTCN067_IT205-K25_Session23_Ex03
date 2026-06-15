import math


def display_flights(flight_list):
    print("----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----")

    if not flight_list:
        print("Không có chuyến bay nào.")
        return

    for index, flight in enumerate(flight_list, start=1):
        water_boxes = math.ceil(flight["passengers"] / 10)

        print(
            f"{index}. Mã: {flight['flight_id']} | "
            f"Khởi hành: {flight['depart_time']} | "
            f"Số khách: {flight['passengers']} | "
            f"Dự phòng: {water_boxes} thùng nước."
        )