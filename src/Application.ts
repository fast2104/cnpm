import { BillDAO } from "./dao/BillDAO.js";
import { CostumeDAO } from "./dao/CostumeDAO.js";
import { CostumeStatDAO } from "./dao/CostumeStatDAO.js";
import { CustomerDAO } from "./dao/CustomerDAO.js";
import { RentingDAO } from "./dao/RentingDAO.js";
import { ReturningDAO } from "./dao/ReturningDAO.js";
import { UserDAO } from "./dao/UserDAO.js";
import { SeedData, type CostumeRentalData } from "./data/SeedData.js";
import { CostumeStat, User } from "./models/Entities.js";
import { BillDetailFrm } from "./views/BillDetailFrm.js";
import type { BaseView } from "./views/BaseView.js";
import { CostumeManagementFrm } from "./views/CostumeManagementFrm.js";
import { CustomerManagementFrm } from "./views/CustomerManagementFrm.js";
import { HomeViewFrm } from "./views/HomeViewFrm.js";
import { ListBillFrm } from "./views/ListBillFrm.js";
import { LoginFrm } from "./views/LoginFrm.js";
import { LoginManagementFrm } from "./views/LoginManagementFrm.js";
import { RentingManagementFrm } from "./views/RentingManagementFrm.js";
import { ReturningManagementFrm } from "./views/ReturningManagementFrm.js";
import { StatisticOfCostumeFrm } from "./views/StatisticOfCostumeFrm.js";

export class CostumeRentalApplication {
  readonly userDAO: UserDAO;
  readonly customerDAO: CustomerDAO;
  readonly costumeDAO: CostumeDAO;
  readonly rentingDAO: RentingDAO;
  readonly returningDAO: ReturningDAO;
  readonly costumeStatDAO: CostumeStatDAO;
  readonly billDAO: BillDAO;
  private currentUser: User | null = null;
  private currentView: BaseView | null = null;

  constructor(
    private readonly rootElement: HTMLElement,
    data: CostumeRentalData = SeedData.create()
  ) {
    this.userDAO = new UserDAO(data.users);
    this.customerDAO = new CustomerDAO(data.customers);
    this.costumeDAO = new CostumeDAO(data.costumes);
    this.rentingDAO = new RentingDAO(data.rentings, data.collaterals);
    this.returningDAO = new ReturningDAO(data.returnings, data.conditions);
    this.costumeStatDAO = new CostumeStatDAO(data.rentings);
    this.billDAO = new BillDAO(data.bills);
  }

  start(): void {
    this.render(new LoginFrm(this));
  }

  login(enteredUser: User): boolean {
    if (!this.userDAO.checkLogin(enteredUser)) {
      return false;
    }
    this.currentUser = this.userDAO.getAuthenticatedManager(enteredUser);
    return true;
  }

  showHomeView(): void {
    this.render(new HomeViewFrm(this));
  }

  showStatisticOfCostume(): void {
    this.render(new StatisticOfCostumeFrm(this));
  }

  showCustomerManagement(): void {
    this.render(new CustomerManagementFrm(this));
  }

  showLoginManagement(): void {
    this.render(new LoginManagementFrm(this));
  }

  showCostumeManagement(): void {
    this.render(new CostumeManagementFrm(this));
  }

  showRentingManagement(): void {
    this.render(new RentingManagementFrm(this));
  }

  showReturningManagement(): void {
    this.render(new ReturningManagementFrm(this));
  }

  showListBill(costume: CostumeStat, statisticView: StatisticOfCostumeFrm): void {
    this.render(new ListBillFrm(this, costume, statisticView));
  }

  showBillDetail(billId: number): void {
    const bill = this.billDAO.getBill(billId);
    if (bill) {
      this.render(new BillDetailFrm(this, bill));
    }
  }

  render(view: BaseView): void {
    this.currentView = view;
    this.rootElement.replaceChildren(view.render());
  }

  getCurrentUser(): User {
    if (!this.currentUser) {
      throw new Error("No store manager is signed in.");
    }
    return this.currentUser;
  }
}
