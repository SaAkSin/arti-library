declare const slot: symbol;
class Beacon { [slot]() { return 8; } }
const reading: number = new Beacon()[slot]();
