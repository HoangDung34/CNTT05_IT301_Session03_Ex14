"""Sinh mã xác thực theo bộ đếm cho thiết bị thanh toán MoMo tại cửa hàng (mô hình đơn giản hóa)."""


def otp_value_v1(seed, counter, mod):
    """Giá trị seed mũ counter rồi lấy phần dư khi chia cho mod (counter >= 0, mod >= 1)."""
    if mod == 1:
        return 0
    if counter == 0:
        return 1

    reduced_seed = seed % mod
    sub_result = otp_value_v1(seed, counter - 1, mod)
    return (reduced_seed * sub_result) % mod


def otp_value_v2(seed, counter, mod):
    """Cùng kết quả với otp_value_v1, cài theo giải pháp thứ hai."""
    if mod == 1:
        return 0

    current_result = 1
    current_base = seed % mod
    remaining_counter = counter

    while remaining_counter > 0:
        if remaining_counter % 2 == 1:
            current_result = (current_result * current_base) % mod
        current_base = (current_base * current_base) % mod
        remaining_counter //= 2

    return current_result


def otp_message(seed, counter, mod):
    """Mã hiển thị 6 chữ số trên thiết bị, dùng giải pháp đã chọn."""
    if mod < 1 or mod > 1_000_000:
        return "Cấu hình thiết bị không hợp lệ."
    if counter < 0:
        return "Bộ đếm không hợp lệ."

    otp_code = otp_value_v2(seed, counter, mod)
    return f"Mã xác thực lần {counter}: {otp_code:06d}"


if __name__ == "__main__":
    print(otp_message(7, 3, 1000000))
    print(otp_message(123457, 10, 999983))
    print(otp_message(123457, 0, 999983))
    print(otp_message(5, 4, 1))
    print(otp_message(123457, -1, 999983))
    print(otp_message(123457, 5000, 999983))
    print(otp_message(123457, 1000000000, 999983))
