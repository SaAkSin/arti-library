trait ReceiptSource {
    fn receipt(&self) -> &'static str;
}

struct CounterSource;
impl ReceiptSource for CounterSource {}

fn main() {}
