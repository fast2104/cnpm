package com.costumerental.dao;

import com.costumerental.model.Costume;
import com.costumerental.model.CostumeStat;
import com.costumerental.model.RentedCostume;
import com.costumerental.model.Renting;
import com.costumerental.util.DateFormatter;
import java.time.LocalDate;
import java.util.ArrayList;
import java.util.Comparator;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

public class CostumeStatDAO {
    private final List<Renting> rentings;

    public CostumeStatDAO(List<Renting> rentings) {
        this.rentings = rentings;
    }

    public boolean checkDate(LocalDate startDate, LocalDate endDate) {
        return startDate != null && endDate != null && !startDate.isAfter(endDate);
    }

    public List<CostumeStat> getCostumeStat(LocalDate startDate, LocalDate endDate) {
        if (!checkDate(startDate, endDate)) {
            throw new IllegalArgumentException("Invalid date entered, please re-enter");
        }

        Map<String, AggregatedStatistic> statistics = new HashMap<>();
        for (Renting renting : rentings) {
            if (!DateFormatter.isWithin(renting.getRentalDay(), startDate, endDate)) {
                continue;
            }
            for (RentedCostume rentedCostume : renting.getRentedCostumes()) {
                Costume costume = rentedCostume.getCostume();
                AggregatedStatistic current = statistics.computeIfAbsent(
                    costume.getCode(),
                    ignored -> new AggregatedStatistic(costume)
                );
                current.numberOfRents += rentedCostume.getAmount();
                current.totalAmountCollected += rentedCostume.totalAmount();
            }
        }

        List<CostumeStat> result = new ArrayList<>();
        for (AggregatedStatistic item : statistics.values()) {
            result.add(new CostumeStat(item.costume, item.numberOfRents, item.totalAmountCollected));
        }
        result.sort(Comparator.comparingInt(CostumeStat::getId));
        return result;
    }

    public List<CostumeStat> sortNumberOfRents(List<CostumeStat> statistics) {
        List<CostumeStat> result = new ArrayList<>(statistics);
        result.sort(Comparator.comparingInt(CostumeStat::getNumberOfRents).reversed());
        return result;
    }

    public List<CostumeStat> sortTotalAmount(List<CostumeStat> statistics) {
        List<CostumeStat> result = new ArrayList<>(statistics);
        result.sort(Comparator.comparingLong(CostumeStat::getTotalAmountCollected).reversed());
        return result;
    }

    private static class AggregatedStatistic {
        private final Costume costume;
        private int numberOfRents;
        private long totalAmountCollected;

        private AggregatedStatistic(Costume costume) {
            this.costume = costume;
        }
    }
}
