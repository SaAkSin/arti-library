use std::any::Any;

fn is_count(reading: &dyn Any) -> bool {
    reading.is::<i32>()
}

fn main() {
    println!("{} {} {}", is_count(&7_i32), is_count(&7_u32), is_count(&"7"));
}
