package com.costumerental.dao;

import com.costumerental.model.Customer;
import java.util.ArrayList;
import java.util.List;
import java.util.Optional;

public class CustomerDAO {
    private final List<Customer> customers;

    public CustomerDAO(List<Customer> customers) {
        this.customers = customers;
    }

    public List<Customer> getAll() {
        return new ArrayList<>(customers);
    }

    public Optional<Customer> getById(int id) {
        return customers.stream().filter(customer -> customer.getId() == id).findFirst();
    }

    public Customer create(String name, String address, String telephone, String email, String identityCardNumber) {
        Customer customer = new Customer(nextId(), name, address, telephone, email, identityCardNumber);
        customers.add(customer);
        return customer;
    }

    private int nextId() {
        return customers.stream().mapToInt(Customer::getId).max().orElse(0) + 1;
    }
}
