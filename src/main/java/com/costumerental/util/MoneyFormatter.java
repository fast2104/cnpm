package com.costumerental.util;

import java.text.NumberFormat;
import java.util.Locale;

public final class MoneyFormatter {
    private MoneyFormatter() {}

    public static String format(long value) {
        return NumberFormat.getNumberInstance(Locale.US).format(value);
    }
}
