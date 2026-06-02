package com.costumerental.model;

public class CostumeStat extends Costume {
    private final int numberOfRents;
    private final long totalAmountCollected;

    public CostumeStat(Costume costume, int numberOfRents, long totalAmountCollected) {
        super(
            costume.getId(),
            costume.getCode(),
            costume.getName(),
            costume.getModel(),
            costume.getGenre(),
            costume.getColor(),
            costume.getPrice()
        );
        this.numberOfRents = numberOfRents;
        this.totalAmountCollected = totalAmountCollected;
    }

    public int getNumberOfRents() {
        return numberOfRents;
    }

    public long getTotalAmountCollected() {
        return totalAmountCollected;
    }
}
