fn seat_code(number: u32) -> String {
    format!("N{}", number)
}

fn main() {
    println!("{}", seat_code("4"));
}
