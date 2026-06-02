package com.costumerental.model;

public class Customer extends Entity {
    private final String name;
    private final String address;
    private final String telephone;
    private final String email;
    private final String identityCardNumber;

    public Customer(int id, String name, String address, String telephone, String email, String identityCardNumber) {
        super(id);
        this.name = name;
        this.address = address;
        this.telephone = telephone;
        this.email = email;
        this.identityCardNumber = identityCardNumber;
    }

    public String getName() {
        return name;
    }

    public String getAddress() {
        return address;
    }

    public String getTelephone() {
        return telephone;
    }

    public String getEmail() {
        return email;
    }

    public String getIdentityCardNumber() {
        return identityCardNumber;
    }
}
