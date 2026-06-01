package com.costumerental.ui;

import com.costumerental.dao.*;
import com.costumerental.data.CostumeRentalData;
import com.costumerental.data.SeedData;
import com.costumerental.model.Bill;
import com.costumerental.model.CostumeStat;
import com.costumerental.model.User;
import java.time.LocalDate;
import javax.swing.JFrame;

public class AppContext {
    private final UserDAO userDAO;
    private final CustomerDAO customerDAO;
    private final CostumeDAO costumeDAO;
    private final RentingDAO rentingDAO;
    private final ReturningDAO returningDAO;
    private final BillDAO billDAO;
    private final CostumeStatDAO costumeStatDAO;
    private User currentUser;
    private JFrame currentFrame;

    public AppContext() {
        CostumeRentalData data = SeedData.create();
        userDAO = new UserDAO(data.getUsers());
        customerDAO = new CustomerDAO(data.getCustomers());
        costumeDAO = new CostumeDAO(data.getCostumes());
        rentingDAO = new RentingDAO(data.getRentings(), data.getCollaterals());
        returningDAO = new ReturningDAO(data.getReturnings(), data.getConditions());
        billDAO = new BillDAO(data.getBills());
        costumeStatDAO = new CostumeStatDAO(data.getRentings());
    }

    public void showLogin() {
        open(new LoginFrame(this));
    }

    public void showHome() {
        open(new HomeFrame(this));
    }

    public void showCustomerManagement() {
        open(new CustomerManagementFrame(this));
    }

    public void showLoginManagement() {
        open(new LoginManagementFrame(this));
    }

    public void showCostumeManagement() {
        open(new CostumeManagementFrame(this));
    }

    public void showRentingManagement() {
        open(new RentingManagementFrame(this));
    }

    public void showReturningManagement() {
        open(new ReturningManagementFrame(this));
    }

    public void showStatistics() {
        open(new StatisticOfCostumeFrame(this));
    }

    public void showListBills(CostumeStat costume, LocalDate startDate, LocalDate endDate) {
        open(new ListBillFrame(this, costume, startDate, endDate));
    }

    public void showBillDetail(Bill bill) {
        open(new BillDetailFrame(this, bill));
    }

    public boolean login(String account, String password) {
        User user = new User(0, account, password, "manager", "");
        return userDAO.getAuthenticatedManager(user)
            .map(found -> {
                currentUser = found;
                return true;
            })
            .orElse(false);
    }

    public User getCurrentUser() {
        if (currentUser == null) {
            throw new IllegalStateException("No user has logged in.");
        }
        return currentUser;
    }

    public UserDAO getUserDAO() {
        return userDAO;
    }

    public CustomerDAO getCustomerDAO() {
        return customerDAO;
    }

    public CostumeDAO getCostumeDAO() {
        return costumeDAO;
    }

    public RentingDAO getRentingDAO() {
        return rentingDAO;
    }

    public ReturningDAO getReturningDAO() {
        return returningDAO;
    }

    public BillDAO getBillDAO() {
        return billDAO;
    }

    public CostumeStatDAO getCostumeStatDAO() {
        return costumeStatDAO;
    }

    private void open(JFrame frame) {
        if (currentFrame != null) {
            currentFrame.dispose();
        }
        currentFrame = frame;
        currentFrame.setVisible(true);
    }
}
