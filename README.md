# Costume Rental Management - Java

Ung dung quan ly cua hang cho thue trang phuc viet bang Java OOP.

## Cong nghe

- Java
- Java Swing cho giao dien desktop
- OOP tach lop theo `model`, `dao`, `data`, `ui`
- Test runner tu viet, khong can Maven/JUnit

## Cau truc

- `src/main/java/com/costumerental/model`: cac lop entity nhu `User`, `Customer`, `Costume`, `Renting`, `Returning`, `Bill`
- `src/main/java/com/costumerental/dao`: cac lop xu ly nghiep vu theo module
- `src/main/java/com/costumerental/data`: du lieu mau
- `src/main/java/com/costumerental/ui`: giao dien Swing
- `src/test/java/com/costumerental/test/ModuleTestRunner.java`: test tung module

## Chay app

```bat
run.bat
```

Dang nhap:

```text
Account: Storemanager
Password: manager
```

## Chay test

```bat
test.bat
```

Test runner hien co cac module:

- login
- customer
- costume
- renting
- returning
- bill
- statistic

## Ghi chu

Project nay da duoc chuyen sang Java. Thu muc `src` hien la Java theo cau truc `src/main/java` va `src/test/java`, khong con la TypeScript.
