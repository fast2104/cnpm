package com.costumerental.ui;

import com.costumerental.model.*;
import com.costumerental.util.DateFormatter;
import com.costumerental.util.MoneyFormatter;
import java.awt.BorderLayout;
import java.awt.Color;
import java.awt.Component;
import java.awt.Dimension;
import java.awt.FlowLayout;
import java.awt.GridLayout;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.util.List;
import javax.swing.*;
import javax.swing.table.DefaultTableModel;

abstract class BaseFrame extends JFrame {
    protected static final Color PURPLE = new Color(114, 0, 203);
    protected final AppContext context;
    protected final JPanel body = new JPanel(new BorderLayout(12, 12));

    BaseFrame(AppContext context, String title, boolean showHomeButton) {
        super(title);
        this.context = context;
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setSize(1120, 650);
        setLocationRelativeTo(null);

        JPanel root = new JPanel(new BorderLayout());
        JLabel headerTitle = new JLabel(title, SwingConstants.CENTER);
        headerTitle.setForeground(Color.WHITE);
        JPanel header = new JPanel(new BorderLayout());
        header.setBackground(PURPLE);
        header.setPreferredSize(new Dimension(0, 50));
        if (showHomeButton) {
            JButton home = new JButton("Home");
            home.addActionListener(event -> context.showHome());
            header.add(home, BorderLayout.WEST);
        }
        header.add(headerTitle, BorderLayout.CENTER);
        root.add(header, BorderLayout.NORTH);
        body.setBorder(BorderFactory.createEmptyBorder(18, 24, 24, 24));
        root.add(body, BorderLayout.CENTER);
        setContentPane(root);
    }

    protected JTable table(DefaultTableModel model) {
        JTable table = new JTable(model);
        table.setRowHeight(28);
        return table;
    }

    protected JPanel formPanel(int rows, int cols) {
        JPanel form = new JPanel(new GridLayout(rows, cols, 12, 10));
        form.setBorder(BorderFactory.createTitledBorder("Input"));
        return form;
    }

    protected JTextField field(String value) {
        return new JTextField(value, 16);
    }

    protected JComboBox<Item<Customer>> customerBox() {
        JComboBox<Item<Customer>> comboBox = new JComboBox<>();
        for (Customer customer : context.getCustomerDAO().getAll()) {
            comboBox.addItem(new Item<>(customer, customer.getName() + " - " + customer.getTelephone()));
        }
        return comboBox;
    }

    protected JComboBox<Item<Costume>> costumeBox() {
        JComboBox<Item<Costume>> comboBox = new JComboBox<>();
        for (Costume costume : context.getCostumeDAO().getAll()) {
            comboBox.addItem(new Item<>(costume, costume.getCode() + " - " + costume.getName()));
        }
        return comboBox;
    }

    protected void addLabeled(JPanel panel, String label, Component component) {
        JPanel wrapper = new JPanel(new BorderLayout(4, 4));
        wrapper.add(new JLabel(label), BorderLayout.NORTH);
        wrapper.add(component, BorderLayout.CENTER);
        panel.add(wrapper);
    }
}

class Item<T> {
    private final T value;
    private final String label;

    Item(T value, String label) {
        this.value = value;
        this.label = label;
    }

    T value() {
        return value;
    }

    @Override
    public String toString() {
        return label;
    }
}

class LoginFrame extends JFrame {
    LoginFrame(AppContext context) {
        super("LOGIN");
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setSize(390, 290);
        setLocationRelativeTo(null);

        JPanel panel = new JPanel(null);
        JLabel title = new JLabel("LOGIN", SwingConstants.CENTER);
        title.setForeground(BaseFrame.PURPLE);
        title.setBounds(0, 35, 390, 28);
        panel.add(title);

        JLabel accountLabel = new JLabel("Account");
        accountLabel.setForeground(BaseFrame.PURPLE);
        accountLabel.setBounds(60, 95, 90, 25);
        panel.add(accountLabel);
        JTextField account = new JTextField();
        account.setBounds(150, 95, 160, 25);
        panel.add(account);

        JLabel passwordLabel = new JLabel("Password");
        passwordLabel.setForeground(BaseFrame.PURPLE);
        passwordLabel.setBounds(60, 130, 90, 25);
        panel.add(passwordLabel);
        JPasswordField password = new JPasswordField();
        password.setBounds(150, 130, 160, 25);
        panel.add(password);

        JLabel message = new JLabel("", SwingConstants.CENTER);
        message.setForeground(Color.RED);
        message.setBounds(0, 205, 390, 25);
        panel.add(message);

        JButton login = new JButton("Login");
        login.setBounds(150, 170, 90, 28);
        login.addActionListener(event -> {
            if (context.login(account.getText().trim(), new String(password.getPassword()))) {
                context.showHome();
            } else {
                message.setText("Invalid account, please log in again");
            }
        });
        panel.add(login);
        setContentPane(panel);
    }
}

class HomeFrame extends BaseFrame {
    HomeFrame(AppContext context) {
        super(context, "Home", false);
        JPanel modules = new JPanel(new GridLayout(3, 2, 18, 18));
        modules.add(button("Customer management", context::showCustomerManagement));
        modules.add(button("Login management", context::showLoginManagement));
        modules.add(button("Costume management", context::showCostumeManagement));
        modules.add(button("Rent costume", context::showRentingManagement));
        modules.add(button("Return costume", context::showReturningManagement));
        modules.add(button("Statistics of costumes", context::showStatistics));
        JPanel center = new JPanel(new FlowLayout(FlowLayout.CENTER, 0, 190));
        center.add(modules);
        body.add(center, BorderLayout.CENTER);
    }

    private JButton button(String label, Runnable action) {
        JButton button = new JButton(label);
        button.setPreferredSize(new Dimension(240, 52));
        button.addActionListener(event -> action.run());
        return button;
    }
}

class CustomerManagementFrame extends BaseFrame {
    CustomerManagementFrame(AppContext context) {
        super(context, "Customer management", true);
        JTextField name = field("");
        JTextField tel = field("");
        JTextField address = field("");
        JTextField email = field("");
        JTextField idCard = field("");

        JPanel form = formPanel(2, 3);
        addLabeled(form, "Name", name);
        addLabeled(form, "Telephone", tel);
        addLabeled(form, "Address", address);
        addLabeled(form, "Email", email);
        addLabeled(form, "ID card number", idCard);
        JButton add = new JButton("Add customer");
        form.add(add);

        DefaultTableModel model = new DefaultTableModel(new String[]{"No", "Name", "Tel", "Address", "Email", "ID card"}, 0);
        JTable table = table(model);
        Runnable reload = () -> {
            model.setRowCount(0);
            int index = 1;
            for (Customer customer : context.getCustomerDAO().getAll()) {
                model.addRow(new Object[]{index++, customer.getName(), customer.getTelephone(), customer.getAddress(), customer.getEmail(), customer.getIdentityCardNumber()});
            }
        };
        add.addActionListener(event -> {
            context.getCustomerDAO().create(name.getText(), address.getText(), tel.getText(), email.getText(), idCard.getText());
            reload.run();
        });
        reload.run();
        body.add(form, BorderLayout.NORTH);
        body.add(new JScrollPane(table), BorderLayout.CENTER);
    }
}

class LoginManagementFrame extends BaseFrame {
    LoginManagementFrame(AppContext context) {
        super(context, "Login management", true);
        JTextField account = field("");
        JPasswordField password = new JPasswordField();
        JTextField role = field("manager");
        JTextField name = field("");
        JPanel form = formPanel(2, 3);
        addLabeled(form, "Account", account);
        addLabeled(form, "Password", password);
        addLabeled(form, "Role", role);
        addLabeled(form, "Name", name);
        JButton add = new JButton("Add account");
        form.add(add);

        DefaultTableModel model = new DefaultTableModel(new String[]{"No", "Account", "Role", "Name"}, 0);
        JTable table = table(model);
        Runnable reload = () -> {
            model.setRowCount(0);
            int index = 1;
            for (User user : context.getUserDAO().getAll()) {
                model.addRow(new Object[]{index++, user.getAccount(), user.getRole(), user.getName()});
            }
        };
        add.addActionListener(event -> {
            context.getUserDAO().create(account.getText(), new String(password.getPassword()), role.getText(), name.getText());
            reload.run();
        });
        reload.run();
        body.add(form, BorderLayout.NORTH);
        body.add(new JScrollPane(table), BorderLayout.CENTER);
    }
}

class CostumeManagementFrame extends BaseFrame {
    CostumeManagementFrame(AppContext context) {
        super(context, "Costume management", true);
        JTextField code = field("");
        JTextField name = field("");
        JTextField modelText = field("");
        JTextField genre = field("");
        JTextField color = field("");
        JTextField price = field("0");
        JPanel form = formPanel(2, 4);
        addLabeled(form, "Code", code);
        addLabeled(form, "Name", name);
        addLabeled(form, "Model", modelText);
        addLabeled(form, "Genre", genre);
        addLabeled(form, "Color", color);
        addLabeled(form, "Price", price);
        JButton add = new JButton("Add costume");
        form.add(add);

        DefaultTableModel model = new DefaultTableModel(new String[]{"No", "Code", "Name", "Model", "Genre", "Color", "Price"}, 0);
        JTable table = table(model);
        Runnable reload = () -> {
            model.setRowCount(0);
            int index = 1;
            for (Costume costume : context.getCostumeDAO().getAll()) {
                model.addRow(new Object[]{index++, costume.getCode(), costume.getName(), costume.getModel(), costume.getGenre(), costume.getColor(), MoneyFormatter.format(costume.getPrice())});
            }
        };
        add.addActionListener(event -> {
            context.getCostumeDAO().create(code.getText(), name.getText(), modelText.getText(), genre.getText(), color.getText(), Long.parseLong(price.getText()));
            reload.run();
        });
        reload.run();
        body.add(form, BorderLayout.NORTH);
        body.add(new JScrollPane(table), BorderLayout.CENTER);
    }
}

class RentingManagementFrame extends BaseFrame {
    RentingManagementFrame(AppContext context) {
        super(context, "Rent costume", true);
        JComboBox<Item<Customer>> customer = customerBox();
        JComboBox<Item<Costume>> costume = costumeBox();
        JTextField rentalDay = field("2026-06-01 09:00");
        JTextField deposit = field("300000");
        JTextField collateralCondition = field("Tot");
        JTextField note = field("");
        JPanel form = formPanel(2, 4);
        addLabeled(form, "Customer", customer);
        addLabeled(form, "Costume", costume);
        addLabeled(form, "Rental day yyyy-MM-dd HH:mm", rentalDay);
        addLabeled(form, "Deposit", deposit);
        addLabeled(form, "Collateral condition", collateralCondition);
        addLabeled(form, "Note", note);
        JButton add = new JButton("Create renting");
        form.add(add);

        DefaultTableModel model = new DefaultTableModel(new String[]{"No", "Customer", "Costume", "Rental day", "Total", "Status"}, 0);
        JTable table = table(model);
        Runnable reload = () -> {
            model.setRowCount(0);
            int index = 1;
            for (Renting renting : context.getRentingDAO().getAll()) {
                RentedCostume rented = renting.getRentedCostumes().get(0);
                model.addRow(new Object[]{index++, renting.getCustomer().getName(), rented.getCostume().getCode(), DateFormatter.displayDateTime(renting.getRentalDay()), MoneyFormatter.format(renting.totalAmount()), renting.isReturned() ? "Returned" : "Renting"});
            }
        };
        add.addActionListener(event -> {
            Item<Customer> customerItem = (Item<Customer>) customer.getSelectedItem();
            Item<Costume> costumeItem = (Item<Costume>) costume.getSelectedItem();
            context.getRentingDAO().createRental(
                DateFormatter.parseInputDateTime(rentalDay.getText()),
                note.getText(),
                context.getCurrentUser(),
                customerItem.value(),
                costumeItem.value(),
                Long.parseLong(deposit.getText()),
                collateralCondition.getText()
            );
            reload.run();
        });
        reload.run();
        body.add(form, BorderLayout.NORTH);
        body.add(new JScrollPane(table), BorderLayout.CENTER);
    }
}

class ReturningManagementFrame extends BaseFrame {
    ReturningManagementFrame(AppContext context) {
        super(context, "Return costume", true);
        JComboBox<Item<Renting>> renting = new JComboBox<>();
        JTextField returnDay = field("2026-06-02 10:00");
        JTextField condition = field("Tot");
        JTextField compensationFee = field("0");
        JTextField note = field("");
        JPanel form = formPanel(2, 4);
        addLabeled(form, "Renting", renting);
        addLabeled(form, "Return day yyyy-MM-dd HH:mm", returnDay);
        addLabeled(form, "Condition", condition);
        addLabeled(form, "Compensation fee", compensationFee);
        addLabeled(form, "Note", note);
        JButton add = new JButton("Create return");
        form.add(add);

        DefaultTableModel model = new DefaultTableModel(new String[]{"No", "Customer", "Costume", "Return day", "Condition", "Compensation", "Note"}, 0);
        JTable table = table(model);
        Runnable reload = () -> {
            renting.removeAllItems();
            for (Renting item : context.getRentingDAO().getActiveRentings()) {
                RentedCostume rented = item.getRentedCostumes().get(0);
                renting.addItem(new Item<>(item, "#" + item.getId() + " - " + item.getCustomer().getName() + " - " + rented.getCostume().getCode()));
            }
            model.setRowCount(0);
            int index = 1;
            for (Returning item : context.getReturningDAO().getAll()) {
                model.addRow(new Object[]{index++, item.getCustomer().getName(), item.getReturnCostume().getRentedCostume().getCostume().getCode(), DateFormatter.displayDateTime(item.getReturnDay()), item.getCondition().getConditionOfCostume(), MoneyFormatter.format(item.getCondition().getCompensationFee()), item.getNote()});
            }
        };
        add.addActionListener(event -> {
            Item<Renting> rentingItem = (Item<Renting>) renting.getSelectedItem();
            if (rentingItem == null) {
                return;
            }
            Returning returning = context.getReturningDAO().createReturn(
                DateFormatter.parseInputDateTime(returnDay.getText()),
                note.getText(),
                context.getCurrentUser(),
                rentingItem.value(),
                condition.getText(),
                Long.parseLong(compensationFee.getText())
            );
            context.getBillDAO().createBill(context.getCurrentUser(), rentingItem.value(), returning);
            reload.run();
        });
        reload.run();
        body.add(form, BorderLayout.NORTH);
        body.add(new JScrollPane(table), BorderLayout.CENTER);
    }
}

class StatisticOfCostumeFrame extends BaseFrame {
    private List<CostumeStat> currentStats = List.of();
    private LocalDate currentStart;
    private LocalDate currentEnd;

    StatisticOfCostumeFrame(AppContext context) {
        super(context, "Statistic of Costume", true);
        JTextField start = field("01/01/2024");
        JTextField end = field("31/12/2024");
        JButton submit = new JButton("Submit");
        JButton sortRents = new JButton("Sort by rents");
        JButton sortAmount = new JButton("Sort by total");
        JPanel form = new JPanel(new FlowLayout());
        form.add(new JLabel("Start date"));
        form.add(start);
        form.add(new JLabel("End date"));
        form.add(end);
        form.add(submit);
        form.add(sortRents);
        form.add(sortAmount);

        DefaultTableModel model = new DefaultTableModel(new String[]{"No", "Code", "Name", "Model", "Genre", "Color", "Price", "Rents", "Total"}, 0);
        JTable table = table(model);
        Runnable reload = () -> {
            model.setRowCount(0);
            int index = 1;
            for (CostumeStat stat : currentStats) {
                model.addRow(new Object[]{index++, stat.getCode(), stat.getName(), stat.getModel(), stat.getGenre(), stat.getColor(), MoneyFormatter.format(stat.getPrice()), stat.getNumberOfRents(), MoneyFormatter.format(stat.getTotalAmountCollected())});
            }
        };
        submit.addActionListener(event -> {
            currentStart = DateFormatter.parseDisplayDate(start.getText());
            currentEnd = DateFormatter.parseDisplayDate(end.getText());
            currentStats = context.getCostumeStatDAO().getCostumeStat(currentStart, currentEnd);
            reload.run();
        });
        sortRents.addActionListener(event -> {
            currentStats = context.getCostumeStatDAO().sortNumberOfRents(currentStats);
            reload.run();
        });
        sortAmount.addActionListener(event -> {
            currentStats = context.getCostumeStatDAO().sortTotalAmount(currentStats);
            reload.run();
        });
        table.addMouseListener(new java.awt.event.MouseAdapter() {
            @Override
            public void mouseClicked(java.awt.event.MouseEvent event) {
                if (event.getClickCount() == 2 && table.getSelectedRow() >= 0 && currentStart != null && currentEnd != null) {
                    context.showListBills(currentStats.get(table.getSelectedRow()), currentStart, currentEnd);
                }
            }
        });
        body.add(form, BorderLayout.NORTH);
        body.add(new JScrollPane(table), BorderLayout.CENTER);
    }
}

class ListBillFrame extends BaseFrame {
    ListBillFrame(AppContext context, CostumeStat costume, LocalDate startDate, LocalDate endDate) {
        super(context, "List Bills", true);
        List<Bill> bills = context.getBillDAO().getListBill(costume.getCode(), startDate, endDate);
        DefaultTableModel model = new DefaultTableModel(new String[]{"No", "Borrower", "Borrowed", "Payment", "Total"}, 0);
        int index = 1;
        for (Bill bill : bills) {
            model.addRow(new Object[]{index++, bill.getNameOfBorrower(), DateFormatter.displayDateTime(bill.getBorrowedDateTime()), DateFormatter.displayDateTime(bill.getPaymentDateTime()), MoneyFormatter.format(bill.getTotalAmount())});
        }
        JTable table = table(model);
        table.addMouseListener(new java.awt.event.MouseAdapter() {
            @Override
            public void mouseClicked(java.awt.event.MouseEvent event) {
                if (event.getClickCount() == 2 && table.getSelectedRow() >= 0) {
                    context.showBillDetail(bills.get(table.getSelectedRow()));
                }
            }
        });
        body.add(new JScrollPane(table), BorderLayout.CENTER);
    }
}

class BillDetailFrame extends BaseFrame {
    BillDetailFrame(AppContext context, Bill bill) {
        super(context, "Bill", true);
        DefaultTableModel model = new DefaultTableModel(new String[]{"Borrower", "Tel", "Address", "Borrowed", "Payment", "Amount", "Total", "Note"}, 0);
        RentedCostume rented = bill.getRenting().getRentedCostumes().get(0);
        model.addRow(new Object[]{
            bill.getCustomer().getName(),
            bill.getCustomer().getTelephone(),
            bill.getCustomer().getAddress(),
            DateFormatter.displayDateTime(bill.getBorrowedDateTime()),
            DateFormatter.displayDateTime(bill.getPaymentDateTime()),
            rented.getAmount(),
            MoneyFormatter.format(bill.getTotalAmount()),
            bill.getReturning().getNote()
        });
        body.add(new JScrollPane(table(model)), BorderLayout.CENTER);
    }
}
