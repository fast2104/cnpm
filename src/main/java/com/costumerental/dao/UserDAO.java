package com.costumerental.dao;

import com.costumerental.model.User;
import java.util.ArrayList;
import java.util.List;
import java.util.Optional;

public class UserDAO {
    private final List<User> users;

    public UserDAO(List<User> users) {
        this.users = users;
    }

    public List<User> getAll() {
        return new ArrayList<>(users);
    }

    public boolean checkLogin(User user) {
        return users.stream().anyMatch(storedUser ->
            storedUser.getAccount().equals(user.getAccount())
                && storedUser.getPassword().equals(user.getPassword())
                && storedUser.getRole().equals("manager")
        );
    }

    public Optional<User> getAuthenticatedManager(User user) {
        return users.stream()
            .filter(storedUser -> storedUser.getAccount().equals(user.getAccount())
                && storedUser.getPassword().equals(user.getPassword())
                && storedUser.getRole().equals("manager"))
            .findFirst();
    }

    public User create(String account, String password, String role, String name) {
        User user = new User(nextId(), account, password, role, name);
        users.add(user);
        return user;
    }

    private int nextId() {
        return users.stream().mapToInt(User::getId).max().orElse(0) + 1;
    }
}
