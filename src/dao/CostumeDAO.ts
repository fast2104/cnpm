import { Costume } from "../models/Entities.js";

export interface CostumeCreateInput {
  code: string;
  name: string;
  model: string;
  genre: string;
  color: string;
  price: number;
}

export class CostumeDAO {
  constructor(private readonly costumes: Costume[]) {}

  getAll(): Costume[] {
    return [...this.costumes];
  }

  getById(id: number): Costume | null {
    return this.costumes.find((costume) => costume.id === id) ?? null;
  }

  create(input: CostumeCreateInput): Costume {
    const costume = new Costume(
      this.nextId(),
      input.code,
      input.name,
      input.model,
      input.genre,
      input.color,
      input.price
    );
    this.costumes.push(costume);
    return costume;
  }

  private nextId(): number {
    return Math.max(0, ...this.costumes.map((costume) => costume.id)) + 1;
  }
}
