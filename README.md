# TeamCity Unscrambler

Công cụ giải mã chuỗi secret TeamCity có prefix `zxx` (3DES/ECB).

## Yêu cầu

- Python 3.8 trở lên

## Cài đặt

### 1. Tạo và kích hoạt virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

Trên Windows (PowerShell):

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 2. Cài dependencies

```bash
pip install -r requirements.txt
```

## Sử dụng

Giải mã một chuỗi scrambled:

```bash
python decrypt.py <scrambled>
```

Ví dụ:

```bash
python decrypt.py zxx
```

Kết quả giải mã sẽ được in ra stdout.

### Xem trợ giúp

Chạy không có tham số hoặc dùng `-h`:

```bash
python decrypt.py
python decrypt.py --help
```

### Lưu ý

- Chuỗi đầu vào phải bắt đầu bằng `zxx`.
- Chỉ dùng trên secret bạn có quyền truy cập.

## Thoát virtual environment

```bash
deactivate
```
