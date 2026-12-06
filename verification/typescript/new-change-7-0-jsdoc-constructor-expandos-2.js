function Badge() { this.count = 2; }
Badge.prototype.current = function () { return this.count; };
const label = new Badge().current();
