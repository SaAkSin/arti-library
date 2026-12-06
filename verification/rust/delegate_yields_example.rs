fn desk_slots() -> impl Iterator<Item = &'static str> {
    std::iter::once("D4").chain(std::iter::once("D7"))
}

fn shipment_slots() -> impl Iterator<Item = &'static str> {
    desk_slots().chain(std::iter::once("다음 구역"))
}

fn main() {
    let mut slots = shipment_slots();
    for slot in &mut slots {
        println!("{}", slot);
    }
    println!("{:?}", slots.next());
}
