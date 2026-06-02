package com.costumerental.model;

public class Collateral extends Entity {
    private final String conditionOfCostume;
    private final long deposit;
    private final String note;

    public Collateral(int id, String conditionOfCostume, long deposit, String note) {
        super(id);
        this.conditionOfCostume = conditionOfCostume;
        this.deposit = deposit;
        this.note = note;
    }

    public String getConditionOfCostume() {
        return conditionOfCostume;
    }

    public long getDeposit() {
        return deposit;
    }

    public String getNote() {
        return note;
    }
}
