package com.costumerental.dao;

import com.costumerental.model.*;
import java.time.LocalDateTime;
import java.util.ArrayList;
import java.util.List;

public class ReturningDAO {
    private final List<Returning> returnings;
    private final List<Condition> conditions;

    public ReturningDAO(List<Returning> returnings, List<Condition> conditions) {
        this.returnings = returnings;
        this.conditions = conditions;
    }

    public List<Returning> getAll() {
        return new ArrayList<>(returnings);
    }

    public Returning createReturn(LocalDateTime returnDay, String note, User user, Renting renting, String conditionOfCostume, long compensationFee) {
        RentedCostume rentedCostume = renting.getRentedCostumes().stream()
            .filter(item -> item.getReturnCostume() == null)
            .findFirst()
            .orElseThrow(() -> new IllegalArgumentException("This renting is already returned."));
        Condition condition = new Condition(nextConditionId(), conditionOfCostume, compensationFee, note);
        conditions.add(condition);
        ReturnCostume returnCostume = new ReturnCostume(nextReturnCostumeId(), rentedCostume.getPrice(), rentedCostume.getAmount(), renting.getCollateral().getDeposit(), rentedCostume);
        rentedCostume.attachReturnCostume(returnCostume);
        Returning returning = new Returning(nextReturningId(), returnDay, note, user, renting.getCustomer(), condition, returnCostume);
        returnings.add(returning);
        return returning;
    }

    private int nextReturningId() {
        return returnings.stream().mapToInt(Returning::getId).max().orElse(0) + 1;
    }

    private int nextConditionId() {
        return conditions.stream().mapToInt(Condition::getId).max().orElse(0) + 1;
    }

    private int nextReturnCostumeId() {
        return returnings.stream().mapToInt(returning -> returning.getReturnCostume().getId()).max().orElse(0) + 1;
    }
}
