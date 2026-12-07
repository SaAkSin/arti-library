mod inbound {
    pub fn label() -> &'static str { "입고" }
}

mod outbound {
    pub fn label() -> &'static str { "출고" }
}

use self::inbound::label as inbound_label;
use self::outbound::label as outbound_label;

fn main() {
    println!("{} / {}", inbound_label(), outbound_label());
}
