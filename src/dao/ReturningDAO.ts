import {
  Condition,
  RentedCostume,
  Renting,
  ReturnCostume,
  Returning,
  User
} from "../models/Entities.js";

export interface ReturningCreateInput {
  returnDay: Date;
  note: string;
  user: User;
  renting: Renting;
  conditionOfCostume: string;
  compensationFee: number;
}

export class ReturningDAO {
  constructor(
    private readonly returnings: Returning[],
    private readonly conditions: Condition[]
  ) {}

  getAll(): Returning[] {
    return [...this.returnings];
  }

  createReturn(input: ReturningCreateInput): Returning {
    const rentedCostume = this.getOpenRentedCostume(input.renting);
    const condition = new Condition(
      this.nextConditionId(),
      input.conditionOfCostume,
      input.compensationFee,
      input.note
    );
    this.conditions.push(condition);

    const returnCostume = new ReturnCostume(
      this.nextReturnCostumeId(),
      rentedCostume.price,
      rentedCostume.amount,
      input.renting.collateral.deposit,
      rentedCostume
    );
    rentedCostume.attachReturnCostume(returnCostume);

    const returning = new Returning(
      this.nextReturningId(),
      input.returnDay,
      input.note,
      input.user,
      input.renting.customer,
      condition,
      returnCostume
    );
    this.returnings.push(returning);
    return returning;
  }

  private getOpenRentedCostume(renting: Renting): RentedCostume {
    const rentedCostume = renting.rentedCostumes.find((item) => !item.returnCostume);
    if (!rentedCostume) {
      throw new Error("This renting is already returned.");
    }
    return rentedCostume;
  }

  private nextReturningId(): number {
    return Math.max(0, ...this.returnings.map((returning) => returning.id)) + 1;
  }

  private nextConditionId(): number {
    return Math.max(0, ...this.conditions.map((condition) => condition.id)) + 1;
  }

  private nextReturnCostumeId(): number {
    return Math.max(0, ...this.returnings.map((returning) => returning.returnCostume.id)) + 1;
  }
}
