package com.costumerental.dao;

import com.costumerental.model.*;
import java.time.LocalDateTime;
import java.util.ArrayList;
import java.util.List;
import java.util.Optional;

public class RentingDAO {
    private final List<Renting> rentings;
    private final List<Collateral> collaterals;

    public RentingDAO(List<Renting> rentings, List<Collateral> collaterals) {
        this.rentings = rentings;
        this.collaterals = collaterals;
    }

    public List<Renting> getAll() {
        return new ArrayList<>(rentings);
    }

    public List<Renting> getActiveRentings() {
        return rentings.stream().filter(renting -> !renting.isReturned()).toList();
    }

    public Optional<Renting> getById(int id) {
        return rentings.stream().filter(renting -> renting.getId() == id).findFirst();
    }

    public Renting createRental(LocalDateTime rentalDay, String note, User user, Customer customer, Costume costume, long deposit, String collateralCondition) {
        Collateral collateral = new Collateral(nextCollateralId(), collateralCondition, deposit, "");
        collaterals.add(collateral);
        Renting renting = new Renting(nextRentingId(), rentalDay, note, user, customer, collateral);
        renting.addRentedCostume(new RentedCostume(nextRentedCostumeId(), costume.getPrice(), 1, costume, renting));
        rentings.add(renting);
        return renting;
    }

    private int nextRentingId() {
        return rentings.stream().mapToInt(Renting::getId).max().orElse(0) + 1;
    }

    private int nextCollateralId() {
        return collaterals.stream().mapToInt(Collateral::getId).max().orElse(0) + 1;
    }

    private int nextRentedCostumeId() {
        return rentings.stream()
            .flatMap(renting -> renting.getRentedCostumes().stream())
            .mapToInt(RentedCostume::getId)
            .max()
            .orElse(0) + 1;
    }
}
