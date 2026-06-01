package com.costumerental.model;

public class Condition extends Entity {
    private final String conditionOfCostume;
    private final long compensationFee;
    private final String note;

    public Condition(int id, String conditionOfCostume, long compensationFee, String note) {
        super(id);
        this.conditionOfCostume = conditionOfCostume;
        this.compensationFee = compensationFee;
        this.note = note;
    }

    public String getConditionOfCostume() {
        return conditionOfCostume;
    }

    public long getCompensationFee() {
        return compensationFee;
    }

    public String getNote() {
        return note;
    }
}
