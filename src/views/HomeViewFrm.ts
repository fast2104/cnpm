import { BaseView } from "./BaseView.js";

export class HomeViewFrm extends BaseView {
  render(): HTMLElement {
    this.renderWindow(
      "Home",
      `
        <div class="home-body">
          <div class="module-grid">
            <button class="primary-button module-button" type="button" data-module="customers">Customer management</button>
            <button class="primary-button module-button" type="button" data-module="login">Login management</button>
            <button class="primary-button module-button" type="button" data-module="costumes">Costume management</button>
            <button class="primary-button module-button" type="button" data-module="renting">Rent costume</button>
            <button class="primary-button module-button" type="button" data-module="returning">Return costume</button>
            <button class="primary-button module-button" type="button" data-module="statistics">Statistics of costumes</button>
          </div>
        </div>
      `
    );
    this.element.querySelectorAll<HTMLButtonElement>("[data-module]").forEach((button) => {
      button.addEventListener("click", () => this.actionPerformed(button.dataset.module ?? ""));
    });
    return this.element;
  }

  private actionPerformed(module: string): void {
    const actions: Record<string, () => void> = {
      customers: () => this.application.showCustomerManagement(),
      login: () => this.application.showLoginManagement(),
      costumes: () => this.application.showCostumeManagement(),
      renting: () => this.application.showRentingManagement(),
      returning: () => this.application.showReturningManagement(),
      statistics: () => this.application.showStatisticOfCostume()
    };
    actions[module]?.();
  }
}
