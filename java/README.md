# Costume Rental Management - Java Version

Đây là bản Java thuần của app quản lý cửa hàng cho thuê trang phục. Bản này dùng:

- Java OOP cho `model`, `dao`, `data`, `ui`.
- Swing cho giao diện desktop đơn giản.
- Test runner tự viết, không cần Maven/JUnit.

## Chạy app

```powershell
cd C:\code\cnpm\java
.\run.bat
```

Đăng nhập:

```text
Account: Storemanager
Password: manager
```

## Chạy test từng module

```powershell
cd C:\code\cnpm\java
.\test.bat
```

Nếu muốn dùng PowerShell script thay vì batch file thì có thể chạy `.\run.ps1` và `.\test.ps1`.

File test chính nằm ở:

```text
src/test/java/com/costumerental/test/ModuleTestRunner.java
```

Trong đó đã tách các hàm test theo module:

- `testLoginModule`
- `testCustomerModule`
- `testCostumeModule`
- `testRentingModule`
- `testReturningModule`
- `testBillModule`
- `testStatisticModule`

Bạn có thể thêm test riêng vào từng hàm hoặc tách ra class test mới nếu muốn.
