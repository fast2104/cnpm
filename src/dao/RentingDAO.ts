import {
  Collateral,
  Costume,
  Customer,
  RentedCostume,
  Renting,
  User
} from "../models/Entities.js";

export interface RentingCreateInput {
  rentalDay: Date;
  note: string;
  user: User;
  customer: Customer;
  costume: Costume;
  collateralDeposit: number;
  collateralCondition: string;
}

export class RentingDAO {
  constructor(
    private readonly rentings: Renting[],
    private readonly collaterals: Collateral[]
  ) {}

  getAll(): Renting[] {
    return [...this.rentings];
  }

  getActiveRentings(): Renting[] {
    return this.rentings.filter((renting) =>
      renting.rentedCostumes.some((rentedCostume) => !rentedCostume.returnCostume)
    );
  }

  getById(id: number): Renting | null {
    return this.rentings.find((renting) => renting.id === id) ?? null;
  }

  createRental(input: RentingCreateInput): Renting {
    const collateral = new Collateral(
      this.nextCollateralId(),
      input.collateralCondition,
      input.collateralDeposit,
      ""
    );
    this.collaterals.push(collateral);

    const renting = new Renting(
      this.nextRentingId(),
      input.rentalDay,
      input.note,
      input.user,
      input.customer,
      collateral
    );
    renting.addRentedCostume(
      new RentedCostume(
        this.nextRentedCostumeId(),
        input.costume.price,
        1,
        input.costume,
        renting
      )
    );
    this.rentings.push(renting);
    return renting;
  }

  private nextRentingId(): number {
    return Math.max(0, ...this.rentings.map((renting) => renting.id)) + 1;
  }

  private nextCollateralId(): number {
    return Math.max(0, ...this.collaterals.map((collateral) => collateral.id)) + 1;
  }

  private nextRentedCostumeId(): number {
    return Math.max(
      0,
      ...this.rentings.flatMap((renting) =>
        renting.rentedCostumes.map((rentedCostume) => rentedCostume.id)
      )
    ) + 1;
  }
}
