namespace Depot { export enum Slot { Extra = 1, Rush = 7 } }
namespace Intake { export enum Slot { Extra = 1, Rush = 8 } }
export function place(value: Depot.Slot): Intake.Slot { return value; }
