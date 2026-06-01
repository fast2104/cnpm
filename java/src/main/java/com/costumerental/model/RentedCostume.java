package com.costumerental.model;

public class RentedCostume extends Entity {
    private final long price;
    private final int amount;
    private final Costume costume;
    private final Renting renting;
    private ReturnCostume returnCostume;

    public RentedCostume(int id, long price, int amount, Costume costume, Renting renting) {
        super(id);
        this.price = price;
        this.amount = amount;
        this.costume = costume;
        this.renting = renting;
    }

    public long totalAmount() {
        return price * amount;
    }

    public void attachReturnCostume(ReturnCostume returnCostume) {
        this.returnCostume = returnCostume;
    }

    public long getPrice() {
        return price;
    }

    public int getAmount() {
        return amount;
    }

    public Costume getCostume() {
        return costume;
    }

    public Renting getRenting() {
        return renting;
    }

    public ReturnCostume getReturnCostume() {
        return returnCostume;
    }
}
