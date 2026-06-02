package com.costumerental.dao;

import com.costumerental.model.Costume;
import java.util.ArrayList;
import java.util.List;
import java.util.Optional;

public class CostumeDAO {
    private final List<Costume> costumes;

    public CostumeDAO(List<Costume> costumes) {
        this.costumes = costumes;
    }

    public List<Costume> getAll() {
        return new ArrayList<>(costumes);
    }

    public Optional<Costume> getById(int id) {
        return costumes.stream().filter(costume -> costume.getId() == id).findFirst();
    }

    public Costume create(String code, String name, String model, String genre, String color, long price) {
        Costume costume = new Costume(nextId(), code, name, model, genre, color, price);
        costumes.add(costume);
        return costume;
    }

    private int nextId() {
        return costumes.stream().mapToInt(Costume::getId).max().orElse(0) + 1;
    }
}
