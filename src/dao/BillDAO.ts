import { Bill, Renting, Returning, User } from "../models/Entities.js";
import { DateFormatter } from "../utils/Formatter.js";

export class BillDAO {
  constructor(private readonly bills: Bill[]) {}

  getListBill(code: string, startDate: Date, endDate: Date): Bill[] {
    return this.bills.filter(
      (bill) => bill.containsCostume(code) &&
        DateFormatter.isWithin(bill.borrowedDateTime, startDate, endDate)
    );
  }

  getBill(id: number): Bill | null {
    return this.bills.find((bill) => bill.id === id) ?? null;
  }

  createBill(user: User, renting: Renting, returning: Returning): Bill {
    const bill = new Bill(
      this.nextId(),
      user,
      renting.customer,
      renting,
      returning
    );
    this.bills.push(bill);
    return bill;
  }

  private nextId(): number {
    return Math.max(0, ...this.bills.map((bill) => bill.id)) + 1;
  }
}
