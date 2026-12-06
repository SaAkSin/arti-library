interface ReceiptSource {
    receipt(): string;
}

class CounterSource implements ReceiptSource {
    receipt(): string {
        return "창구 영수증";
    }
}

var counter: ReceiptSource = new CounterSource();
console.log(counter.receipt());
