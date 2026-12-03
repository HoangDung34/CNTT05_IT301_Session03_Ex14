# Phân tích và thiết kế: mã xác thực theo bộ đếm

## 1. Input / Output

| Hàm | Đầu vào | Hợp lệ | Bẫy |
|---|---|---|---|
| `otp_value_v1(seed, counter, mod)` | `int, int, int` | `int` (`seed^counter % mod`) | Bẫy 1: `1`; Bẫy 2: `0`; Bẫy 3: dư chuẩn. |
| `otp_value_v2(seed, counter, mod)` | `int, int, int` | `int` (`seed^counter % mod`) | Bẫy 1: `1`; Bẫy 2: `0`; Bẫy 3: dư chuẩn. |
| `otp_message(seed, counter, mod)` | `int, int, int` | `str` (`"Mã xác thực lần ...: XXXXXX"`) | Bẫy 4: `"Bộ đếm không hợp lệ."` / `"Cấu hình thiết bị không hợp lệ."`. |

## 2. Giải pháp 1 (Đệ quy giảm 1)

- Ý tưởng: Nhân dần `seed` mỗi lần giảm `counter` đi 1, lấy `% mod` liên tục để tránh tràn số.
- Ví dụ (`7^3 mod 10^6`):** `v1(7,3) -> v1(7,2) -> v1(7,1) -> v1(7,0)=1 => 343`.
- Mã giả:
  - Nếu `mod == 1`: trả `0`; nếu `counter == 0`: trả `1`.
  - Trả `(seed % mod * otp_value_v1(seed, counter - 1, mod)) % mod`.
- 3 câu hỏi kiểm tra:Dừng khi `counter == 0` hoặc `mod == 1`; thu hẹp `counter - 1`; gộp bằng nhân `% mod`.
- Call stack lớn nhất: `counter + 1`.

## 3. Giải pháp 2 (Lũy thừa nhị phân - lặp)

- Ý tưởng: Chia đôi `counter` mỗi vòng, bình phương `base` và nhân vào `res` khi `counter` lẻ, giữ `% mod` từng bước.
- Ví dụ (`7^3 mod 10^6`):** `c=3` (lẻ) -> `res=7, base=49, c=1`; `c=1` (lẻ) -> `res=343, c=0`.
- Mã giả:
  - Nếu `mod == 1`: trả `0`. `res = 1`, `base = seed % mod`.
  - Khi `counter > 0`: lẻ thì `res = (res * base) % mod`; `base = (base * base) % mod`; `counter //= 2`. Trả `res`.
- 3 câu hỏi kiểm tra: Không dùng đệ quy (dùng vòng lặp).
- Call stack lớn nhất: `1`.

## 4. Đo thời gian và số lời gọi

| Kích thước | GP1 (s) | GP2 (s) | Lời gọi GP1 | Lời gọi GP2 |
|---|---|---|---|---|
| `100` | `~0.00002` | `~0.000002` | 101 | 1 |
| `200` | `~0.00004` | `~0.000002` | 201 | 1 |
| `400` | `~0.00008` | `~0.000003` | 401 | 1 |
| `800` | `~0.00016` | `~0.000003` | 801 | 1 |
| `10^6` | `RecursionError` | `~0.000005` | - | 1 |
| `10^9` | `RecursionError` | `~0.000006` | - | 1 |

Môi trường: Python 3.14, Windows 11, Intel Core i7.

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | `O(counter)` | `O(log counter)` |
| Bộ nhớ phụ (Big-O) | `O(counter)` | `O(1)` |
| Kết quả đo | Chậm, lỗi stack khi `counter` lớn | Rất nhanh (`< 1ms` với `10^9`) |
| Dễ đọc, dễ bảo trì | Rất dễ | Hơi phức tạp hơn, vẫn rõ ràng |
| Phù hợp bối cảnh | Không (lỗi stack trên máy yếu) | Có (nhanh, bộ nhớ `O(1)`) |

**Chọn:** Giải pháp 2 — nhanh `< 2s` với `counter = 10^9` và bộ nhớ `O(1)`, không bị `RecursionError` trên thiết bị yếu.

## 6. Chạy tay (`seed=3, counter=13, mod=1000`)

| Lời gọi / vòng | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Bước 1 | `c=13 -> c=12` | `c=13` (lẻ): `res=3, base=9, c=6` |
| Bước 2 | `c=12 -> c=11` | `c=6` (chẵn): `res=3, base=81, c=3` |
| Bước 3 | `c=11 -> ... -> c=0 (trả 1)` | `c=3` (lẻ): `res=243, base=561, c=1` |
| Quay lên / Kết thúc | Trả ngược lên -> `527` | `c=1` (lẻ): `res=527, c=0 -> 527` |

Tổng số phép nhân: GP1 `13`, GP2 `5`.