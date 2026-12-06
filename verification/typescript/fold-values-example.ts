function addCharge(balance: number, charge: number): number {
    return balance + charge;
}

var charges = [4, 3, 2];
var empty: number[] = [];
console.log(charges.reduce(addCharge, 10), empty.reduce(addCharge, 10));
