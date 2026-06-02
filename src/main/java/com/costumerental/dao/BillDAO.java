package com.costumerental.dao;

import com.costumerental.model.Bill;
import com.costumerental.model.Renting;
import com.costumerental.model.Returning;
import com.costumerental.model.User;
import com.costumerental.util.DateFormatter;
import java.time.LocalDate;
import java.util.ArrayList;
import java.util.List;
import java.util.Optional;

public class BillDAO {
    private final List<Bill> bills;

    public BillDAO(List<Bill> bills) {
        this.bills = bills;
    }

    public List<Bill> getAll() {
        return new ArrayList<>(bills);
    }

    public List<Bill> getListBill(String costumeCode, LocalDate startDate, LocalDate endDate) {
        return bills.stream()
            .filter(bill -> bill.containsCostume(costumeCode))
            .filter(bill -> DateFormatter.isWithin(bill.getBorrowedDateTime(), startDate, endDate))
            .toList();
    }

    public Optional<Bill> getBill(int id) {
        return bills.stream().filter(bill -> bill.getId() == id).findFirst();
    }

    public Bill createBill(User user, Renting renting, Returning returning) {
        Bill bill = new Bill(nextId(), user, renting.getCustomer(), renting, returning);
        bills.add(bill);
        return bill;
    }

    private int nextId() {
        return bills.stream().mapToInt(Bill::getId).max().orElse(0) + 1;
    }
}
