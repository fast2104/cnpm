import { TextFormatter } from "../utils/Formatter.js";
import { BaseView } from "./BaseView.js";

export class LoginManagementFrm extends BaseView {
  private message = "";

  render(): HTMLElement {
    const rows = this.application.userDAO.getAll().map((user, index) => `
      <tr>
        <td>${index + 1}</td>
        <td>${TextFormatter.escape(user.account)}</td>
        <td>${TextFormatter.escape(user.role)}</td>
        <td>${TextFormatter.escape(user.name)}</td>
      </tr>
    `).join("");

    this.renderWindow(
      "Login management",
      `
        <main class="content">
          <form class="management-form" id="login-management-form">
            <div class="form-grid">
              <label class="field-stack">
                <span>Account</span>
                <input name="account" required>
              </label>
              <label class="field-stack">
                <span>Password</span>
                <input name="password" type="password" required>
              </label>
              <label class="field-stack">
                <span>Role</span>
                <select name="role" required>
                  <option value="manager">manager</option>
                  <option value="admin">admin</option>
                  <option value="sale">sale</option>
                  <option value="staff">staff</option>
                  <option value="warehouse">warehouse</option>
                </select>
              </label>
              <label class="field-stack">
                <span>Name</span>
                <input name="name" required>
              </label>
            </div>
            <div class="form-actions">
              <button class="primary-button" type="submit">Add account</button>
              <span class="status-message">${TextFormatter.escape(this.message)}</span>
            </div>
          </form>
          <div class="table-frame">
            <table class="data-table">
              <thead>
                <tr>
                  <th>No</th>
                  <th>Account</th>
                  <th>Role</th>
                  <th>Name</th>
                </tr>
              </thead>
              <tbody>${rows}</tbody>
            </table>
          </div>
        </main>
      `,
      true
    );
    this.requiredElement<HTMLFormElement>("#login-management-form").addEventListener(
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
    const user = this.application.userDAO.create({
      account: String(form.get("account")).trim(),
      password: String(form.get("password")),
      role: String(form.get("role")),
      name: String(form.get("name")).trim()
    });
    this.message = `Added account ${user.account}`;
    this.application.render(this);
  }
}
