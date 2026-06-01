package com.costumerental.model;

public class User extends Entity {
    private final String account;
    private final String password;
    private final String role;
    private final String name;

    public User(int id, String account, String password, String role, String name) {
        super(id);
        this.account = account;
        this.password = password;
        this.role = role;
        this.name = name;
    }

    public String getAccount() {
        return account;
    }

    public String getPassword() {
        return password;
    }

    public String getRole() {
        return role;
    }

    public String getName() {
        return name;
    }
}
