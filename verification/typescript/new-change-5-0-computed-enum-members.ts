declare function readCharge(): number;
enum Charge { Included = 1, Metered = readCharge() }
const token: Charge.Metered = Charge.Metered;
