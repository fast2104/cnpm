import { User } from "../models/Entities.js";

export interface UserCreateInput {
  account: string;
  password: string;
  role: string;
  name: string;
}

export class UserDAO {
  constructor(private readonly users: User[]) {}

  getAll(): User[] {
    return [...this.users];
  }

  create(input: UserCreateInput): User {
    const user = new User(
      this.nextId(),
      input.account,
      input.password,
      input.role,
      input.name
    );
    this.users.push(user);
    return user;
  }

  checkLogin(user: User): boolean {
    return this.users.some(
      (storedUser) => storedUser.account === user.account &&
        storedUser.password === user.password &&
        storedUser.role === "manager"
    );
  }

  getAuthenticatedManager(user: User): User | null {
    return this.users.find(
      (storedUser) => storedUser.account === user.account &&
        storedUser.password === user.password &&
        storedUser.role === "manager"
    ) ?? null;
  }

  private nextId(): number {
    return Math.max(0, ...this.users.map((user) => user.id)) + 1;
  }
}
