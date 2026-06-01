import { Renting } from "../models/Entities.js";
import { DateFormatter, TextFormatter } from "../utils/Formatter.js";
import { BaseView } from "./BaseView.js";

export class ReturningManagementFrm extends BaseView {
  private message = "";

  render(): HTMLElement {
    const activeRentings = this.application.rentingDAO.getActiveRentings();
    const rentingOptions = activeRentings.length === 0
      ? '<option value="">No active renting</option>'
      : activeRentings.map((renting) => `
        <option value="${renting.id}">#${renting.id} - ${TextFormatter.escape(renting.customer.name)} - ${TextFormatter.escape(this.costumeLabel(renting))}</option>
      `).join("");

    const rows = this.application.returningDAO.getAll().map((returning, index) => `
      <tr>
        <td>${index + 1}</td>
        <td>${TextFormatter.escape(returning.customer.name)}</td>
        <td>${TextFormatter.escape(returning.returnCostume.rentedCostume.costume.code)}</td>
        <td>${DateFormatter.displayDateTime(returning.returnDay)}</td>
        <td>${TextFormatter.escape(returning.condition.conditionOfCostume)}</td>
        <td>${TextFormatter.currency(returning.condition.compensationFee)}</td>
        <td>${TextFormatter.escape(returning.note)}</td>
      </tr>
    `).join("");

    this.renderWindow(
      "Return costume",
      `
        <main class="content">
          <form class="management-form" id="returning-form">
            <div class="form-grid">
              <label class="field-stack">
                <span>Renting</span>
                <select name="rentingId" required>${rentingOptions}</select>
              </label>
              <label class="field-stack">
                <span>Return day</span>
                <input name="returnDay" type="datetime-local" value="${DateFormatter.displayDateTimeLocal(new Date())}" required>
              </label>
              <label class="field-stack">
                <span>Condition of costume</span>
                <input name="conditionOfCostume" value="Tot" required>
              </label>
              <label class="field-stack">
                <span>Compensation fee</span>
                <input name="compensationFee" type="number" min="0" value="0" required>
              </label>
              <label class="field-stack">
                <span>Note</span>
                <input name="note">
              </label>
            </div>
            <div class="form-actions">
              <button class="primary-button" type="submit" ${activeRentings.length === 0 ? "disabled" : ""}>Create return</button>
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
                  <th>Return day</th>
                  <th>Condition</th>
                  <th>Compensation fee</th>
                  <th>Note</th>
                </tr>
              </thead>
              <tbody>${rows}</tbody>
            </table>
          </div>
        </main>
      `,
      true
    );
    this.requiredElement<HTMLFormElement>("#returning-form").addEventListener(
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
    const returnDay = DateFormatter.parseDateTimeLocal(String(form.get("returnDay")));
    const renting = this.application.rentingDAO.getById(Number(form.get("rentingId")));

    if (!returnDay || !renting) {
      this.message = "Invalid returning data";
      this.application.render(this);
      return;
    }

    const returning = this.application.returningDAO.createReturn({
      returnDay,
      note: String(form.get("note")).trim(),
      user: this.application.getCurrentUser(),
      renting,
      conditionOfCostume: String(form.get("conditionOfCostume")).trim(),
      compensationFee: Number(form.get("compensationFee"))
    });
    const bill = this.application.billDAO.createBill(
      this.application.getCurrentUser(),
      renting,
      returning
    );
    this.message = `Created return #${returning.id} and bill #${bill.id}`;
    this.application.render(this);
  }

  private costumeLabel(renting: Renting): string {
    const rentedCostume = renting.rentedCostumes[0];
    return rentedCostume ? `${rentedCostume.costume.code} - ${rentedCostume.costume.name}` : "";
  }
}
