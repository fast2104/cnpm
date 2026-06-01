# Costume Rental Management - Statistics of Costumes

Ứng dụng web TypeScript triển khai hệ thống **Costume Rental Management** theo hướng mở rộng từ báo cáo thiết kế ban đầu. Giao diện vẫn giữ kiểu tối giản của mockup: màn hình trắng, thanh tiêu đề tím, bảng dữ liệu đơn giản và các form quản lý trực tiếp.

## Chạy ứng dụng

Yêu cầu Node.js và cài phụ thuộc dự án một lần:

```powershell
npm.cmd install
```

```powershell
npm.cmd start
```

Mở `http://localhost:3000` và đăng nhập:

```text
Account:  Storemanager
Password: manager
```

Để chạy kiểm thử nghiệp vụ:

```powershell
npm.cmd test
```

Để chỉ kiểm tra kiểu dữ liệu TypeScript:

```powershell
npm.cmd run typecheck
```

## Luồng chức năng

1. Đăng nhập tài khoản store manager.
2. Vào `Customer management` để thêm và xem khách hàng.
3. Vào `Login management` để thêm và xem tài khoản đăng nhập.
4. Vào `Costume management` để thêm và xem trang phục.
5. Vào `Rent costume` để lập phiếu thuê cho một khách hàng và trang phục.
6. Vào `Return costume` để trả trang phục, ghi tình trạng, phí đền bù và tự tạo hóa đơn.
7. Vào `Statistics of costumes` để xem thống kê thuê, sắp xếp và xem chi tiết hóa đơn như module ban đầu.

## Thiết kế OOP

- `src/models/Entities.ts`: entity `User`, `Costume`, `CostumeStat`, `Customer`, `Renting`, `Returning`, `RentedCostume`, `ReturnCostume`, `Collateral`, `Condition`, `Bill`.
- `src/dao`: các DAO cho đăng nhập, khách hàng, trang phục, thuê, trả, hóa đơn và thống kê.
- `src/views`: mỗi màn hình là một lớp view riêng, gồm login, home, quản lý khách, quản lý tài khoản, quản lý trang phục, thuê, trả, thống kê, danh sách hóa đơn và chi tiết hóa đơn.
- `src/Application.ts`: controller điều hướng và kết nối DAO với các view.
- `src/data/SeedData.ts`: dữ liệu bảng mẫu trong test plan, tạo thành object graph thay cho cơ sở dữ liệu ngoài.
- `server.ts`: server tĩnh TypeScript; lệnh chạy sẽ biên dịch nguồn vào `dist/` trước khi mở app.

Ảnh mockup được trích từ file báo cáo và lưu tại `docs/reference/interface-design.png` để đối chiếu khi xây dựng giao diện.

## Ghi chú dữ liệu

Báo cáo ghi không nhất quán tổng tiền của `AV003`: bảng dữ liệu gốc có 5 lượt thuê với giá `320,000`, tương ứng `1,600,000`, trong khi một dòng expected result ghi `1,800,000`. Ứng dụng tính tổng từ các bản ghi thuê, nên hiển thị `1,600,000`.
