enum ShippingFailure {
    MissingLabel { shipment: &'static str },
    Capacity { requested: u32, limit: u32 },
}

fn ship(has_label: bool, requested: u32) -> Result<(), ShippingFailure> {
    if !has_label {
        Err(ShippingFailure::MissingLabel { shipment: "S-42" })
    } else if requested > 4 {
        Err(ShippingFailure::Capacity { requested: requested, limit: 4 })
    } else {
        Ok(())
    }
}

fn main() {
    for &(has_label, requested) in [(true, 4), (false, 4), (true, 5)].iter() {
        match ship(has_label, requested) {
            Ok(()) => println!("배송 가능"),
            Err(ShippingFailure::MissingLabel { shipment }) => println!("배송표 재발급: {}", shipment),
            Err(ShippingFailure::Capacity { requested, limit }) => println!("수량 조정: {} / {}", requested, limit),
        }
    }
}
