package com.costumerental.model;

import java.time.LocalDateTime;

public class Returning extends Entity {
    private final LocalDateTime returnDay;
    private final String note;
    private final User user;
    private final Customer customer;
    private final Condition condition;
    private final ReturnCostume returnCostume;

    public Returning(int id, LocalDateTime returnDay, String note, User user, Customer customer, Condition condition, ReturnCostume returnCostume) {
        super(id);
        this.returnDay = returnDay;
        this.note = note;
        this.user = user;
        this.customer = customer;
        this.condition = condition;
        this.returnCostume = returnCostume;
    }

    public LocalDateTime getReturnDay() {
        return returnDay;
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

    public Condition getCondition() {
        return condition;
    }

    public ReturnCostume getReturnCostume() {
        return returnCostume;
    }
}
