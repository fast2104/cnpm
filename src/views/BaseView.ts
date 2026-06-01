import type { CostumeRentalApplication } from "../Application.js";

export abstract class BaseView {
  protected readonly element: HTMLElement;

  constructor(protected readonly application: CostumeRentalApplication) {
    this.element = document.createElement("section");
  }

  abstract render(): HTMLElement;

  protected renderWindow(title: string, content: string, showHomeAction = false): void {
    this.element.className = "application-window";
    this.element.innerHTML = `
      <header class="window-header">
        ${showHomeAction ? '<button class="header-action" type="button">Home</button>' : ""}
        <span>${title}</span>
      </header>
      ${content}
    `;

    if (showHomeAction) {
      this.requiredElement<HTMLButtonElement>(".header-action").addEventListener(
        "click",
        () => this.application.showHomeView()
      );
    }
  }

  protected requiredElement<T extends Element>(selector: string): T {
    const element = this.element.querySelector<T>(selector);
    if (!element) {
      throw new Error(`Required element was not rendered: ${selector}`);
    }
    return element;
  }
}
