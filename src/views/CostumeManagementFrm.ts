import { TextFormatter } from "../utils/Formatter.js";
import { BaseView } from "./BaseView.js";

export class CostumeManagementFrm extends BaseView {
  private message = "";

  render(): HTMLElement {
    const rows = this.application.costumeDAO.getAll().map((costume, index) => `
      <tr>
        <td>${index + 1}</td>
        <td>${TextFormatter.escape(costume.code)}</td>
        <td>${TextFormatter.escape(costume.name)}</td>
        <td>${TextFormatter.escape(costume.model)}</td>
        <td>${TextFormatter.escape(costume.genre)}</td>
        <td>${TextFormatter.escape(costume.color)}</td>
        <td>${TextFormatter.currency(costume.price)}</td>
      </tr>
    `).join("");

    this.renderWindow(
      "Costume management",
      `
        <main class="content">
          <form class="management-form" id="costume-form">
            <div class="form-grid">
              <label class="field-stack">
                <span>Code</span>
                <input name="code" required>
              </label>
              <label class="field-stack">
                <span>Name</span>
                <input name="name" required>
              </label>
              <label class="field-stack">
                <span>Model</span>
                <input name="model" required>
              </label>
              <label class="field-stack">
                <span>Genre</span>
                <input name="genre" required>
              </label>
              <label class="field-stack">
                <span>Color</span>
                <input name="color" required>
              </label>
              <label class="field-stack">
                <span>Price</span>
                <input name="price" type="number" min="0" required>
              </label>
            </div>
            <div class="form-actions">
              <button class="primary-button" type="submit">Add costume</button>
              <span class="status-message">${TextFormatter.escape(this.message)}</span>
            </div>
          </form>
          <div class="table-frame">
            <table class="data-table">
              <thead>
                <tr>
                  <th>No</th>
                  <th>Code</th>
                  <th>Name</th>
                  <th>Model</th>
                  <th>Genre</th>
                  <th>Color</th>
                  <th>Price</th>
                </tr>
              </thead>
              <tbody>${rows}</tbody>
            </table>
          </div>
        </main>
      `,
      true
    );
    this.requiredElement<HTMLFormElement>("#costume-form").addEventListener(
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
    const costume = this.application.costumeDAO.create({
      code: String(form.get("code")).trim(),
      name: String(form.get("name")).trim(),
      model: String(form.get("model")).trim(),
      genre: String(form.get("genre")).trim(),
      color: String(form.get("color")).trim(),
      price: Number(form.get("price"))
    });
    this.message = `Added costume ${costume.code}`;
    this.application.render(this);
  }
}
