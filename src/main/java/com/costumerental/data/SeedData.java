package com.costumerental.data;

import com.costumerental.model.*;
import com.costumerental.util.DateFormatter;
import java.util.ArrayList;
import java.util.List;

public final class SeedData {
    private SeedData() {}

    public static CostumeRentalData create() {
        List<User> users = createUsers();
        List<Costume> costumes = createCostumes();
        List<Customer> customers = createCustomers();
        List<Collateral> collaterals = createCollaterals();
        List<Condition> conditions = createConditions();
        User manager = findById(users, 1);
        List<Renting> rentings = createRentings(manager, costumes, customers, collaterals);
        List<Returning> returnings = createReturnings(manager, rentings, customers, conditions);
        List<Bill> bills = createBills(manager, rentings, returnings);
        return new CostumeRentalData(users, costumes, customers, collaterals, conditions, rentings, returnings, bills);
    }

    private static List<User> createUsers() {
        return new ArrayList<>(List.of(
            new User(1, "Storemanager", "manager", "manager", "Store Manager"),
            new User(2, "Admin", "admin", "admin", "Administrative Manager"),
            new User(3, "Salesagent", "saleagent", "sale", "Sales Agent"),
            new User(4, "Accountstaff", "accountstaff", "staff", "Account Staff"),
            new User(5, "Warehousemanager", "warehousemanager", "warehouse", "Warehouse Manager")
        ));
    }

    private static List<Costume> createCostumes() {
        return new ArrayList<>(List.of(
            new Costume(1, "AD001", "Ao Dai", "AD-2023", "Traditional", "White", 300000),
            new Costume(2, "VD002", "Evening Gown", "VD-2024", "Modern", "Red", 500000),
            new Costume(3, "AV003", "Suit", "AV-2022", "Office", "Black", 320000)
        ));
    }

    private static List<Customer> createCustomers() {
        return new ArrayList<>(List.of(
            new Customer(1, "Nguyen Dieu Anh", "Thuy Khue, Ha Noi", "0834022701", "dieuanhnguyen@gmail.com", "0012042701"),
            new Customer(2, "Trinh Hoang Anh", "Hoang Mai, Ha Noi", "0838020112", "hoanganhtrinh@gmail.com", "0012080112"),
            new Customer(3, "Nguyen Ha Anh", "O Cho Dua, Ha Noi", "0834022506", "haanhnguyen@gmail.com", "0012042506"),
            new Customer(4, "Tran Anh Dung", "To Huu, Ha Noi", "0337588200", "dungtrananh@gmail.com", "0012043009"),
            new Customer(5, "Nguyen Viet Tu", "Ba Dinh, Ha Noi", "0337588201", "tunguyenviet@gmail.com", "0012041204"),
            new Customer(6, "Do Hai Long", "Hoang Mai, Ha Noi", "0337588202", "longdohai@gmail.com", "0012041205"),
            new Customer(7, "Do Tien Anh", "Hai Ba Trung, Ha Noi", "0337588203", "tienanhdo@gmail.com", "0012041206"),
            new Customer(8, "Dang Tran Tien", "Cau Giay, Ha Noi", "0337588204", "tiendangtran@gmail.com", "0012041207"),
            new Customer(9, "Do Thuy Anh", "Tay Ho, Ha Noi", "0337588205", "thuyanhdo@gmail.com", "0012041208"),
            new Customer(10, "Tran Binh An", "Giai Phong, Ha Noi", "0337588206", "antranbinh@gmail.com", "0012041209"),
            new Customer(11, "Pham Thi Ngoc", "Kim Ma, Ha Noi", "0337588207", "ngocphamthi@gmail.com", "0012041210"),
            new Customer(12, "Nguyen Ngoc Linh", "Co Nhue, Ha Noi", "0337588208", "linhnguyenngoc@gmail.com", "0012041211")
        ));
    }

    private static List<Collateral> createCollaterals() {
        long[] deposits = {400000, 400000, 400000, 400000, 500000, 500000, 500000, 300000, 300000, 300000, 300000, 300000};
        List<Collateral> result = new ArrayList<>();
        for (int i = 0; i < deposits.length; i++) {
            result.add(new Collateral(i + 1, "Tot", deposits[i], ""));
        }
        return result;
    }

    private static List<Condition> createConditions() {
        Object[][] rows = {
            {"Tot", 0L, ""}, {"Binh thuong", 0L, ""}, {"Binh thuong", 0L, ""},
            {"Bung chi", 0L, ""}, {"Dinh ban", 0L, ""}, {"Binh thuong", 0L, ""},
            {"Binh thuong", 0L, ""}, {"Tot", 0L, ""}, {"Binh thuong", 0L, ""},
            {"Rach nhe", 200000L, "Den bu 200,000"}, {"Binh thuong", 0L, ""}, {"Dinh ban", 0L, ""}
        };
        List<Condition> result = new ArrayList<>();
        for (int i = 0; i < rows.length; i++) {
            result.add(new Condition(i + 1, (String) rows[i][0], (Long) rows[i][1], (String) rows[i][2]));
        }
        return result;
    }

    private static List<Renting> createRentings(User manager, List<Costume> costumes, List<Customer> customers, List<Collateral> collaterals) {
        Object[][] rows = {
            {"01-01-2024 18:25", 9, 2}, {"12-02-2024 13:20", 10, 2}, {"06-04-2024 06:40", 11, 2},
            {"29-09-2024 12:15", 12, 2}, {"01-10-2024 14:00", 2, 1}, {"25-10-2024 16:15", 3, 1},
            {"27-10-2024 10:30", 1, 1}, {"23-11-2024 08:30", 4, 3}, {"26-11-2024 08:35", 5, 3},
            {"01-12-2024 10:20", 6, 3}, {"09-12-2024 13:50", 7, 3}, {"20-12-2024 14:00", 8, 3}
        };
        List<Renting> result = new ArrayList<>();
        for (int i = 0; i < rows.length; i++) {
            Costume costume = findById(costumes, (Integer) rows[i][2]);
            Renting renting = new Renting(
                i + 1,
                DateFormatter.parseDisplayDateTime((String) rows[i][0]),
                "",
                manager,
                findById(customers, (Integer) rows[i][1]),
                collaterals.get(i)
            );
            renting.addRentedCostume(new RentedCostume(i + 1, costume.getPrice(), 1, costume, renting));
            result.add(renting);
        }
        return result;
    }

    private static List<Returning> createReturnings(User manager, List<Renting> rentings, List<Customer> customers, List<Condition> conditions) {
        String[] dates = {
            "02-01-2024 20:25", "13-02-2024 13:00", "07-04-2024 08:20", "30-09-2024 12:30",
            "02-10-2024 10:30", "26-10-2025 12:00", "28-10-2024 09:45", "24-11-2024 10:00",
            "27-11-2024 10:35", "02-12-2024 10:50", "10-12-2024 12:50", "21-12-2024 17:00"
        };
        List<Returning> result = new ArrayList<>();
        for (int i = 0; i < dates.length; i++) {
            Renting renting = rentings.get(i);
            RentedCostume rentedCostume = renting.getRentedCostumes().get(0);
            ReturnCostume returnCostume = new ReturnCostume(i + 1, rentedCostume.getPrice(), rentedCostume.getAmount(), renting.getCollateral().getDeposit(), rentedCostume);
            rentedCostume.attachReturnCostume(returnCostume);
            result.add(new Returning(
                i + 1,
                DateFormatter.parseDisplayDateTime(dates[i]),
                conditions.get(i).getNote(),
                manager,
                findById(customers, renting.getCustomer().getId()),
                conditions.get(i),
                returnCostume
            ));
        }
        return result;
    }

    private static List<Bill> createBills(User manager, List<Renting> rentings, List<Returning> returnings) {
        List<Bill> result = new ArrayList<>();
        for (int i = 0; i < rentings.size(); i++) {
            result.add(new Bill(i + 1, manager, rentings.get(i).getCustomer(), rentings.get(i), returnings.get(i)));
        }
        return result;
    }

    private static <T extends Entity> T findById(List<T> items, int id) {
        return items.stream()
            .filter(item -> item.getId() == id)
            .findFirst()
            .orElseThrow(() -> new IllegalArgumentException("Missing seeded item id " + id));
    }
}
