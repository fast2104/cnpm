package com.costumerental.data;

import com.costumerental.model.*;
import java.util.List;

public class CostumeRentalData {
    private final List<User> users;
    private final List<Costume> costumes;
    private final List<Customer> customers;
    private final List<Collateral> collaterals;
    private final List<Condition> conditions;
    private final List<Renting> rentings;
    private final List<Returning> returnings;
    private final List<Bill> bills;

    public CostumeRentalData(
        List<User> users,
        List<Costume> costumes,
        List<Customer> customers,
        List<Collateral> collaterals,
        List<Condition> conditions,
        List<Renting> rentings,
        List<Returning> returnings,
        List<Bill> bills
    ) {
        this.users = users;
        this.costumes = costumes;
        this.customers = customers;
        this.collaterals = collaterals;
        this.conditions = conditions;
        this.rentings = rentings;
        this.returnings = returnings;
        this.bills = bills;
    }

    public List<User> getUsers() {
        return users;
    }

    public List<Costume> getCostumes() {
        return costumes;
    }

    public List<Customer> getCustomers() {
        return customers;
    }

    public List<Collateral> getCollaterals() {
        return collaterals;
    }

    public List<Condition> getConditions() {
        return conditions;
    }

    public List<Renting> getRentings() {
        return rentings;
    }

    public List<Returning> getReturnings() {
        return returnings;
    }

    public List<Bill> getBills() {
        return bills;
    }
}
