package com.costumerental.util;

import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.LocalTime;
import java.time.format.DateTimeFormatter;

public final class DateFormatter {
    private static final DateTimeFormatter DISPLAY_DATE = DateTimeFormatter.ofPattern("dd/MM/yyyy");
    private static final DateTimeFormatter DISPLAY_DATE_TIME = DateTimeFormatter.ofPattern("dd-MM-yyyy HH:mm");
    private static final DateTimeFormatter LOCAL_INPUT = DateTimeFormatter.ofPattern("yyyy-MM-dd HH:mm");

    private DateFormatter() {}

    public static LocalDate parseDisplayDate(String value) {
        return LocalDate.parse(value.trim(), DISPLAY_DATE);
    }

    public static LocalDateTime parseDisplayDateTime(String value) {
        return LocalDateTime.parse(value.trim(), DISPLAY_DATE_TIME);
    }

    public static LocalDateTime parseInputDateTime(String value) {
        return LocalDateTime.parse(value.trim(), LOCAL_INPUT);
    }

    public static String displayDateTime(LocalDateTime value) {
        return value.format(DISPLAY_DATE_TIME);
    }

    public static boolean isWithin(LocalDateTime value, LocalDate startDate, LocalDate endDate) {
        return !value.isBefore(startDate.atStartOfDay())
            && !value.isAfter(LocalDateTime.of(endDate, LocalTime.MAX));
    }
}
