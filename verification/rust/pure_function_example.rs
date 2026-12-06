fn shelf_slots(rows: u32, slots_per_row: u32) -> u32 {
    rows * slots_per_row
}

fn main() {
    println!("{} {}", shelf_slots(3, 7), shelf_slots(3, 7));
}
