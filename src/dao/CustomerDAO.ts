import { Customer } from "../models/Entities.js";

export interface CustomerCreateInput {
  name: string;
  address: string;
  telephone: string;
  email: string;
  identityCardNumber: string;
}

export class CustomerDAO {
  constructor(private readonly customers: Customer[]) {}

  getAll(): Customer[] {
    return [...this.customers];
  }

  getById(id: number): Customer | null {
    return this.customers.find((customer) => customer.id === id) ?? null;
  }

  create(input: CustomerCreateInput): Customer {
    const customer = new Customer(
      this.nextId(),
      input.name,
      input.address,
      input.telephone,
      input.email,
      input.identityCardNumber
    );
    this.customers.push(customer);
    return customer;
  }

  private nextId(): number {
    return Math.max(0, ...this.customers.map((customer) => customer.id)) + 1;
  }
}
