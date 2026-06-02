package com.costumerental.test;

import com.costumerental.dao.*;
import com.costumerental.data.CostumeRentalData;
import com.costumerental.data.SeedData;
import com.costumerental.model.*;
import com.costumerental.util.DateFormatter;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.util.List;

public class ModuleTestRunner {
    private final UserDAO userDAO;
    private final CustomerDAO customerDAO;
    private final CostumeDAO costumeDAO;
    private final RentingDAO rentingDAO;
    private final ReturningDAO returningDAO;
    private final CostumeStatDAO costumeStatDAO;
    private final BillDAO billDAO;
    private final LocalDate yearStart = DateFormatter.parseDisplayDate("01/01/2024");
    private final LocalDate yearEnd = DateFormatter.parseDisplayDate("31/12/2024");

    public ModuleTestRunner() {
        CostumeRentalData data = SeedData.create();
        userDAO = new UserDAO(data.getUsers());
        customerDAO = new CustomerDAO(data.getCustomers());
        costumeDAO = new CostumeDAO(data.getCostumes());
        rentingDAO = new RentingDAO(data.getRentings(), data.getCollaterals());
        returningDAO = new ReturningDAO(data.getReturnings(), data.getConditions());
        costumeStatDAO = new CostumeStatDAO(data.getRentings());
        billDAO = new BillDAO(data.getBills());
    }

    public static void main(String[] args) {
        ModuleTestRunner runner = new ModuleTestRunner();
        runner.testLoginModule();
        runner.testCustomerModule();
        runner.testCostumeModule();
        runner.testRentingModule();
        runner.testReturningModule();
        runner.testBillModule();
        runner.testStatisticModule();
        System.out.println("All Java module tests passed.");
    }

    private void testLoginModule() {
        assertTrue(userDAO.checkLogin(new User(0, "Storemanager", "manager", "manager", "")), "manager login should pass");
        assertFalse(userDAO.checkLogin(new User(0, "Storemanager", "wrong", "manager", "")), "wrong password should fail");
        User created = userDAO.create("Manager2", "manager2", "manager", "Second Manager");
        assertEquals("Manager2", created.getAccount(), "created account");
        assertTrue(userDAO.checkLogin(new User(0, "Manager2", "manager2", "manager", "")), "created manager can login");
    }

    private void testCustomerModule() {
        int before = customerDAO.getAll().size();
        Customer customer = customerDAO.create("Le Minh Chau", "Dong Da, Ha Noi", "0900000001", "chau@example.com", "0012999999");
        assertEquals(before + 1, customerDAO.getAll().size(), "customer count");
        assertEquals("Le Minh Chau", customerDAO.getById(customer.getId()).orElseThrow().getName(), "customer lookup");
    }

    private void testCostumeModule() {
        int before = costumeDAO.getAll().size();
        Costume costume = costumeDAO.create("CT999", "Ceremony Dress", "CD-2026", "Ceremony", "Blue", 450000);
        assertEquals(before + 1, costumeDAO.getAll().size(), "costume count");
        assertEquals("CT999", costumeDAO.getById(costume.getId()).orElseThrow().getCode(), "costume lookup");
    }

    private void testRentingModule() {
        User manager = getManager();
        Customer customer = customerDAO.create("Workflow Customer", "Cau Giay, Ha Noi", "0911111111", "workflow@example.com", "0012111111");
        Costume costume = costumeDAO.create("WF001", "Workflow Costume", "WF-2026", "Modern", "Green", 250000);
        Renting renting = rentingDAO.createRental(
            LocalDateTime.of(2026, 6, 1, 9, 0),
            "Workflow renting",
            manager,
            customer,
            costume,
            250000,
            "Tot"
        );
        assertTrue(rentingDAO.getActiveRentings().stream().anyMatch(item -> item.getId() == renting.getId()), "new renting is active");
        assertEquals(250000L, renting.totalAmount(), "renting total");
    }

    private void testReturningModule() {
        User manager = getManager();
        Customer customer = customerDAO.create("Return Customer", "Ba Dinh, Ha Noi", "0922222222", "return@example.com", "0012222222");
        Costume costume = costumeDAO.create("RT001", "Return Costume", "RT-2026", "Modern", "Yellow", 350000);
        Renting renting = rentingDAO.createRental(
            LocalDateTime.of(2026, 6, 3, 9, 0),
            "Return workflow renting",
            manager,
            customer,
            costume,
            350000,
            "Tot"
        );
        Returning returning = returningDAO.createReturn(
            LocalDateTime.of(2026, 6, 4, 10, 0),
            "Returned",
            manager,
            renting,
            "Tot",
            0
        );
        Bill bill = billDAO.createBill(manager, renting, returning);
        assertFalse(rentingDAO.getActiveRentings().stream().anyMatch(item -> item.getId() == renting.getId()), "returned renting is inactive");
        assertEquals(350000L, bill.getTotalAmount(), "return bill total");
    }

    private void testBillModule() {
        List<Bill> bills = billDAO.getListBill("AD001", yearStart, yearEnd);
        assertEquals(3, bills.size(), "AD001 bill count");
        Bill detail = billDAO.getBill(7).orElseThrow();
        assertEquals("Nguyen Dieu Anh", detail.getCustomer().getName(), "bill customer");
        assertEquals("0834022701", detail.getCustomer().getTelephone(), "bill telephone");
        assertEquals(300000L, detail.getTotalAmount(), "bill total");
    }

    private void testStatisticModule() {
        List<CostumeStat> statistics = costumeStatDAO.getCostumeStat(yearStart, yearEnd);
        assertEquals(3, statistics.size(), "statistic count");
        CostumeStat aoDai = statistics.stream().filter(item -> item.getCode().equals("AD001")).findFirst().orElseThrow();
        CostumeStat gown = statistics.stream().filter(item -> item.getCode().equals("VD002")).findFirst().orElseThrow();
        CostumeStat suit = statistics.stream().filter(item -> item.getCode().equals("AV003")).findFirst().orElseThrow();
        assertEquals(3, aoDai.getNumberOfRents(), "AD001 rents");
        assertEquals(900000L, aoDai.getTotalAmountCollected(), "AD001 total");
        assertEquals(4, gown.getNumberOfRents(), "VD002 rents");
        assertEquals(2000000L, gown.getTotalAmountCollected(), "VD002 total");
        assertEquals(5, suit.getNumberOfRents(), "AV003 rents");
        assertEquals(1600000L, suit.getTotalAmountCollected(), "AV003 total");
        assertEquals("AV003", costumeStatDAO.sortNumberOfRents(statistics).get(0).getCode(), "sort by rents");
        assertEquals("VD002", costumeStatDAO.sortTotalAmount(statistics).get(0).getCode(), "sort by total");
    }

    private User getManager() {
        return userDAO.getAuthenticatedManager(new User(0, "Storemanager", "manager", "manager", ""))
            .orElseThrow();
    }

    private static void assertTrue(boolean actual, String message) {
        if (!actual) {
            throw new AssertionError(message);
        }
    }

    private static void assertFalse(boolean actual, String message) {
        if (actual) {
            throw new AssertionError(message);
        }
    }

    private static void assertEquals(Object expected, Object actual, String message) {
        if (!expected.equals(actual)) {
            throw new AssertionError(message + ": expected <" + expected + "> but was <" + actual + ">");
        }
    }
}
