use std::any::Any;

struct Station {
    count: u32,
}

fn main() {
    let station = Station { count: 21 };
    let erased: &dyn Any = &station;
    println!("타입 일치: {}", erased.is::<Station>());
    println!("다른 타입: {}", erased.is::<String>());
    if let Some(actual) = erased.downcast_ref::<Station>() {
        println!("조회: {}", actual.count);
    }
}
