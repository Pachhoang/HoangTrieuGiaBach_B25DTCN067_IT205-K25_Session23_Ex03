from datetime import datetime


def check_duplicate_id(flight_id, flight_list):
    normalized_id = flight_id.strip().upper()

    for flight in flight_list:
        if flight["flight_id"] == normalized_id:
            return True

    return False


def add_flight(flight_list):
    print("----- TIẾP NHẬN CHUYẾN BAY MỚI -----")

    flight_id = input("Nhập mã chuyến bay: ").strip().upper()

    if check_duplicate_id(flight_id, flight_list):
        print("Lỗi: Mã chuyến bay đã tồn tại.")
        return

    while True:
        try:
            passengers = int(input("Nhập số lượng hành khách: "))

            if passengers < 0:
                print("Số lượng hành khách phải >= 0.")
                continue

            break

        except ValueError:
            print("Vui lòng nhập số nguyên.")

    while True:
        depart_time = input(
            "Nhập thời gian cất cánh (YYYY-MM-DD HH:MM:SS): "
        )

        try:
            datetime.strptime(
                depart_time,
                "%Y-%m-%d %H:%M:%S"
            )
            break

        except ValueError:
            print(
                "Sai định dạng thời gian! "
                "Vui lòng nhập đúng chuẩn YYYY-MM-DD HH:MM:SS"
            )

    while True:
        try:
            duration_min = int(input("Nhập số phút bay: "))

            if duration_min <= 0:
                print("Số phút bay phải > 0.")
                continue

            break

        except ValueError:
            print("Vui lòng nhập số nguyên.")

    flight_list.append(
        {
            "flight_id": flight_id,
            "passengers": passengers,
            "depart_time": depart_time,
            "duration_min": duration_min
        }
    )

    print(f">> Thêm chuyến bay {flight_id} thành công!")