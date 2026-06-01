package com.costumerental;

import com.costumerental.ui.AppContext;
import javax.swing.SwingUtilities;

public class MainApp {
    public static void main(String[] args) {
        SwingUtilities.invokeLater(() -> new AppContext().showLogin());
    }
}
