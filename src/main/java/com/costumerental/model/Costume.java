package com.costumerental.model;

public class Costume extends Entity {
    private final String code;
    private final String name;
    private final String model;
    private final String genre;
    private final String color;
    private final long price;

    public Costume(int id, String code, String name, String model, String genre, String color, long price) {
        super(id);
        this.code = code;
        this.name = name;
        this.model = model;
        this.genre = genre;
        this.color = color;
        this.price = price;
    }

    public String getCode() {
        return code;
    }

    public String getName() {
        return name;
    }

    public String getModel() {
        return model;
    }

    public String getGenre() {
        return genre;
    }

    public String getColor() {
        return color;
    }

    public long getPrice() {
        return price;
    }
}
