package com.costumerental.model;

public class ReturnCostume extends Entity {
    private final long price;
    private final int amount;
    private final long deposit;
    private final RentedCostume rentedCostume;

    public ReturnCostume(int id, long price, int amount, long deposit, RentedCostume rentedCostume) {
        super(id);
        this.price = price;
        this.amount = amount;
        this.deposit = deposit;
        this.rentedCostume = rentedCostume;
    }

    public long getPrice() {
        return price;
    }

    public int getAmount() {
        return amount;
    }

    public long getDeposit() {
        return deposit;
    }

    public RentedCostume getRentedCostume() {
        return rentedCostume;
    }
}
