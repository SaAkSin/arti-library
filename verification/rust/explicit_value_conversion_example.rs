fn main() {
    for raw in ["42", "0", "broken", "", "2147483648"].iter() {
        match raw.parse::<i32>() {
            Ok(value) => println!("{}", value),
            Err(_) => println!("invalid"),
        }
    }
    println!("{}", 42_i32.to_string());
}
