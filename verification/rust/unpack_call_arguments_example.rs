fn seat_label(row: &str, seat: u32) -> String {
    format!("{}-{}", row, seat)
}

fn main() {
    let position = ("B", 4);
    let (row, seat) = position;
    println!("{}", seat_label(row, seat));
}
