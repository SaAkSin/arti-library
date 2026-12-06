interface ReceiptSource {
    receipt(): string;
}

class CounterSource implements ReceiptSource {
}
