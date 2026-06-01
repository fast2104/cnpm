import { TextFormatter } from "../utils/Formatter.js";
import { BaseView } from "./BaseView.js";

export class CustomerManagementFrm extends BaseView {
  private message = "";

  render(): HTMLElement {
    const rows = this.application.customerDAO.getAll().map((customer, index) => `
      <tr>
        <td>${index + 1}</td>
        <td>${TextFormatter.escape(customer.name)}</td>
        <td>${TextFormatter.escape(customer.telephone)}</td>
        <td>${TextFormatter.escape(customer.address)}</td>
        <td>${TextFormatter.escape(customer.email)}</td>
        <td>${TextFormatter.escape(customer.identityCardNumber)}</td>
      </tr>
    `).join("");

    this.renderWindow(
      "Customer management",
      `
        <main class="content">
          <form class="management-form" id="customer-form">
            <div class="form-grid">
              <label class="field-stack">
                <span>Name</span>
                <input name="name" required>
              </label>
              <label class="field-stack">
                <span>Telephone</span>
                <input name="telephone" required>
              </label>
              <label class="field-stack">
                <span>Address</span>
                <input name="address" required>
              </label>
              <label class="field-stack">
                <span>Email</span>
                <input name="email" type="email" required>
              </label>
              <label class="field-stack">
                <span>ID card number</span>
                <input name="identityCardNumber" required>
              </label>
            </div>
            <div class="form-actions">
              <button class="primary-button" type="submit">Add customer</button>
              <span class="status-message">${TextFormatter.escape(this.message)}</span>
            </div>
          </form>
          <div class="table-frame">
            <table class="data-table">
              <thead>
                <tr>
                  <th>No</th>
                  <th>Name</th>
                  <th>Tel</th>
                  <th>Address</th>
                  <th>Email</th>
                  <th>ID card number</th>
                </tr>
              </thead>
              <tbody>${rows}</tbody>
            </table>
          </div>
        </main>
      `,
      true
    );
    this.requiredElement<HTMLFormElement>("#customer-form").addEventListener(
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
    const customer = this.application.customerDAO.create({
      name: String(form.get("name")).trim(),
      address: String(form.get("address")).trim(),
      telephone: String(form.get("telephone")).trim(),
      email: String(form.get("email")).trim(),
      identityCardNumber: String(form.get("identityCardNumber")).trim()
    });
    this.message = `Added customer ${customer.name}`;
    this.application.render(this);
  }
}
