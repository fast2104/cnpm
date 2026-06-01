import { Renting } from "../models/Entities.js";
import { DateFormatter, TextFormatter } from "../utils/Formatter.js";
import { BaseView } from "./BaseView.js";

export class RentingManagementFrm extends BaseView {
  private message = "";

  render(): HTMLElement {
    const rows = this.application.rentingDAO.getAll().map((renting, index) => `
      <tr>
        <td>${index + 1}</td>
        <td>${TextFormatter.escape(renting.customer.name)}</td>
        <td>${TextFormatter.escape(this.costumeLabel(renting))}</td>
        <td>${DateFormatter.displayDateTime(renting.rentalDay)}</td>
        <td>${TextFormatter.currency(renting.totalAmount())}</td>
        <td>${this.isReturned(renting) ? "Returned" : "Renting"}</td>
      </tr>
    `).join("");

    const customerOptions = this.application.customerDAO.getAll().map((customer) => `
      <option value="${customer.id}">${TextFormatter.escape(customer.name)} - ${TextFormatter.escape(customer.telephone)}</option>
    `).join("");
    const costumeOptions = this.application.costumeDAO.getAll().map((costume) => `
      <option value="${costume.id}">${TextFormatter.escape(costume.code)} - ${TextFormatter.escape(costume.name)}</option>
    `).join("");

    this.renderWindow(
      "Rent costume",
      `
        <main class="content">
          <form class="management-form" id="renting-form">
            <div class="form-grid">
              <label class="field-stack">
                <span>Customer</span>
                <select name="customerId" required>${customerOptions}</select>
              </label>
              <label class="field-stack">
                <span>Costume</span>
                <select name="costumeId" required>${costumeOptions}</select>
              </label>
              <label class="field-stack">
                <span>Rental day</span>
                <input name="rentalDay" type="datetime-local" value="${DateFormatter.displayDateTimeLocal(new Date())}" required>
              </label>
              <label class="field-stack">
                <span>Collateral condition</span>
                <input name="collateralCondition" value="Tot" required>
              </label>
              <label class="field-stack">
                <span>Deposit</span>
                <input name="deposit" type="number" min="0" value="300000" required>
              </label>
              <label class="field-stack">
                <span>Note</span>
                <input name="note">
              </label>
            </div>
            <div class="form-actions">
              <button class="primary-button" type="submit">Create renting</button>
              <span class="status-message">${TextFormatter.escape(this.message)}</span>
            </div>
          </form>
          <div class="table-frame">
            <table class="data-table">
              <thead>
                <tr>
                  <th>No</th>
                  <th>Customer</th>
                  <th>Costume</th>
                  <th>Rental day</th>
                  <th>Total amount</th>
                  <th>Status</th>
                </tr>
              </thead>
              <tbody>${rows}</tbody>
            </table>
          </div>
        </main>
      `,
      true
    );
    this.requiredElement<HTMLFormElement>("#renting-form").addEventListener(
      "submit",
      this.actionPerformed.bind(this)
    );
    return this.element;
  }

  private actionPerformed(event: SubmitEvent): void {
    event.preventDefault();
    if (!(event.currentTarget instanceof HTMLFormElement)) {
      return;
    }
    const form = new FormData(event.currentTarget);
    const rentalDay = DateFormatter.parseDateTimeLocal(String(form.get("rentalDay")));
    const customer = this.application.customerDAO.getById(Number(form.get("customerId")));
    const costume = this.application.costumeDAO.getById(Number(form.get("costumeId")));

    if (!rentalDay || !customer || !costume) {
      this.message = "Invalid renting data";
      this.application.render(this);
      return;
    }

    const renting = this.application.rentingDAO.createRental({
      rentalDay,
      note: String(form.get("note")).trim(),
      user: this.application.getCurrentUser(),
      customer,
      costume,
      collateralDeposit: Number(form.get("deposit")),
      collateralCondition: String(form.get("collateralCondition")).trim()
    });
    this.message = `Created renting #${renting.id}`;
    this.application.render(this);
  }

  private costumeLabel(renting: Renting): string {
    const rentedCostume = renting.rentedCostumes[0];
    return rentedCostume ? `${rentedCostume.costume.code} - ${rentedCostume.costume.name}` : "";
  }

  private isReturned(renting: Renting): boolean {
    return renting.rentedCostumes.every((rentedCostume) => rentedCostume.returnCostume);
  }
}
