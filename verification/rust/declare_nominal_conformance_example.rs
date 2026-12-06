trait ReceiptSource {
    fn receipt(&self) -> &'static str;
}

struct CounterSource;

impl ReceiptSource for CounterSource {
    fn receipt(&self) -> &'static str {
        "창구 영수증"
    }
}

fn main() {
    println!("{}", CounterSource.receipt());
}
