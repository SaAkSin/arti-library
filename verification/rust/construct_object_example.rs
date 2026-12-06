struct Rack {
    code: String,
    capacity: u32,
}

impl Rack {
    fn new(code: String, capacity: u32) -> Self {
        Self { code, capacity }
    }
}

fn main() {
    let rack = Rack::new(String::from("서가 A"), 12);
    println!("{} {}", rack.code, rack.capacity);
}
