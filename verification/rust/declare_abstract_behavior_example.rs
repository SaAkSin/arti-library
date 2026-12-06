trait Shipment {
    fn destination(&self) -> &'static str;

    fn label(&self) -> String {
        format!("행선지: {}", self.destination())
    }
}

struct PickupShipment;

impl Shipment for PickupShipment {
    fn destination(&self) -> &'static str {
        "서쪽 창고"
    }
}

fn main() {
    println!("{}", PickupShipment.label());
}
