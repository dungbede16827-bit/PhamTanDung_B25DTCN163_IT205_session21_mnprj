import logging


logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

logger = logging.getLogger(__name__)


def show_devices(devices_list: list) -> None:
    """
    Hiển thị danh sách thiết bị
    """

    logger.debug(
        f"Hiển thị {len(devices_list)} thiết bị"
    )

    if not devices_list:
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
        return

    print(
        f"{'MÃ THIẾT BỊ':<15}"
        f"{'VỊ TRÍ':<25}"
        f"{'CHỈ SỐ CŨ':>15}"
        f"{'CHỈ SỐ MỚI':>15}"
        f"{'TRẠNG THÁI':>15}"
    )

    for device in devices_list:
        print(
            f"{device['id']:<15}"
            f"{device['location']:<25}"
            f"{device['old_index']:>15}"
            f"{device['new_index']:>15}"
            f"{device['status']:>15}"
        )


def input_number(message: str) -> int:
    """
    Nhập số có validate
    """

    while True:
        try:
            number = int(input(message))

            if number < 0:
                raise ValueError

            return number

        except ValueError:

            logger.error(
                "Nhập sai định dạng số"
            )

            print(
                "[Lỗi] (ERR-E03): "
                "Định dạng không hợp lệ! "
                "Chỉ số điện phải >=0"
            )


def update_indices(devices_list: list) -> None:
    """
    Cập nhật chỉ số điện
    """

    logger.debug("Bắt đầu cập nhật chỉ số")

    device_id = input(
        "Nhập mã thiết bị cần cập nhật: "
    ).upper()


    device = None

    for item in devices_list:
        if item["id"] == device_id:
            device = item
            break


    if device is None:

        print(
            "[Lỗi] (ERR-E01): "
            "Mã thiết bị không tồn tại!"
        )

        return


    old_index = input_number(
        "Nhập chỉ số cũ: "
    )


    while True:

        new_index = input_number(
            "Nhập chỉ số mới: "
        )

        if new_index < old_index:

            print(
                "[Lỗi] (ERR-E02): "
                "Chỉ số mới không được nhỏ hơn chỉ số cũ!"
            )

            continue

        break


    device["old_index"] = old_index
    device["new_index"] = new_index


    logger.info(
        f"Đã cập nhật thiết bị {device_id}"
    )


    print(
        "[Thành công]: "
        f"Thiết bị {device_id} đã cập nhật!"
    )


def trigger_overload_alert(devices_list: list) -> None:
    """
    Kích hoạt cảnh báo quá tải
    """

    device_id = input(
        "Nhập mã thiết bị cần cảnh báo: "
    ).upper()


    device = None

    for item in devices_list:

        if item["id"] == device_id:
            device = item
            break


    if device is None:

        print(
            "[Lỗi] (ERR-E01): "
            "Không tìm thấy thiết bị!"
        )

        return


    if device["status"] == "Overload":

        print(
            "[Lỗi] (ERR-E04): "
            "Thiết bị đã Overload trước đó!"
        )

        return


    energy = (
        device["new_index"]
        -
        device["old_index"]
    )


    if energy > 5000:

        device["status"] = "Overload"


        logger.warning(
            f"Thiết bị {device_id} vượt ngưỡng"
        )


        print(
            "[Thành công]: "
            f"{device_id} chuyển sang OVERLOAD"
        )


    else:

        print(
            "Thiết bị chưa vượt mức cảnh báo"
        )



def calculate_energy_financials(
        devices_list: list
) -> tuple:
    """
    Tính toán tài chính năng lượng
    """

    logger.debug(
        "Đang tính toán tài chính"
    )


    total_kwh = 0


    for device in devices_list:

        total_kwh += (
            device["new_index"]
            -
            device["old_index"]
        )


    price = 3000


    if total_kwh >= 50000:

        discount = 0.03

    else:

        discount = 0


    total_money = (
        total_kwh
        *
        price
        *
        (1 - discount)
    )


    return (
        total_kwh,
        discount,
        total_money
    )



def main():

    devices = [

        {
            "id": "M01",
            "location": "Mechanical Shop A",
            "old_index": 1200,
            "new_index": 4500,
            "status": "Normal"
        },

        {
            "id": "M02",
            "location": "Assembly Line B",
            "old_index": 2300,
            "new_index": 8500,
            "status": "Overload"
        }

    ]


    while True:


        print(
            """
=============================
 SMART ENERGY MONITOR

1. Xem danh sách thiết bị
2. Cập nhật chỉ số điện
3. Kích hoạt cảnh báo
4. Tính chi phí năng lượng
5. Thoát

=============================
"""
        )


        try:

            choice = int(
                input(
                    "Chọn chức năng: "
                )
            )


            match choice:


                case 1:

                    show_devices(devices)


                case 2:

                    update_indices(devices)


                case 3:

                    trigger_overload_alert(
                        devices
                    )


                case 4:


                    result = calculate_energy_financials(
                        devices
                    )


                    print(
                        "Tổng kWh:",
                        result[0]
                    )


                    print(
                        "Chiết khấu:",
                        result[1] * 100,
                        "%"
                    )


                    print(
                        "Tiền điện:",
                        result[2],
                        "VNĐ"
                    )



                case 5:

                    print(
                        "Cảm ơn đã sử dụng hệ thống!"
                    )

                    break


                case _:

                    print(
                        "[Lỗi] (ERR-E05)"
                    )


        except ValueError:


            logger.error(
                "Sai lựa chọn menu"
            )

            print(
                "[Lỗi] (ERR-E05): "
                "Vui lòng nhập số 1-5"
            )



if __name__ == "__main__":

    main()