package com.costumerental.model;

import java.time.LocalDateTime;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class Renting extends Entity {
    private final LocalDateTime rentalDay;
    private final String note;
    private final User user;
    private final Customer customer;
    private final Collateral collateral;
    private final List<RentedCostume> rentedCostumes = new ArrayList<>();

    public Renting(int id, LocalDateTime rentalDay, String note, User user, Customer customer, Collateral collateral) {
        super(id);
        this.rentalDay = rentalDay;
        this.note = note;
        this.user = user;
        this.customer = customer;
        this.collateral = collateral;
    }

    public void addRentedCostume(RentedCostume rentedCostume) {
        rentedCostumes.add(rentedCostume);
    }

    public long totalAmount() {
        return rentedCostumes.stream().mapToLong(RentedCostume::totalAmount).sum();
    }

    public boolean isReturned() {
        return rentedCostumes.stream().allMatch(item -> item.getReturnCostume() != null);
    }

    public LocalDateTime getRentalDay() {
        return rentalDay;
    }

    public String getNote() {
        return note;
    }

    public User getUser() {
        return user;
    }

    public Customer getCustomer() {
        return customer;
    }

    public Collateral getCollateral() {
        return collateral;
    }

    public List<RentedCostume> getRentedCostumes() {
        return Collections.unmodifiableList(rentedCostumes);
    }
}
