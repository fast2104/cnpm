package com.costumerental.model;

import java.time.LocalDateTime;

public class Bill extends Entity {
    private final User user;
    private final Customer customer;
    private final Renting renting;
    private final Returning returning;

    public Bill(int id, User user, Customer customer, Renting renting, Returning returning) {
        super(id);
        this.user = user;
        this.customer = customer;
        this.renting = renting;
        this.returning = returning;
    }

    public boolean containsCostume(String code) {
        return renting.getRentedCostumes().stream()
            .anyMatch(item -> item.getCostume().getCode().equals(code));
    }

    public String getNameOfBorrower() {
        return customer.getName();
    }

    public LocalDateTime getBorrowedDateTime() {
        return renting.getRentalDay();
    }

    public LocalDateTime getPaymentDateTime() {
        return returning.getReturnDay();
    }

    public long getTotalAmount() {
        return renting.totalAmount();
    }

    public User getUser() {
        return user;
    }

    public Customer getCustomer() {
        return customer;
    }

    public Renting getRenting() {
        return renting;
    }

    public Returning getReturning() {
        return returning;
    }
}
