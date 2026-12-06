class Rack {
    code: string;
    capacity: number;

    constructor(code: string, capacity: number) {
        this.code = code;
        this.capacity = capacity;
    }
}

var rack = new Rack("서가 A", 12);
console.log(rack.code, rack.capacity);
