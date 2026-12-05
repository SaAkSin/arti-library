fn main() {
    enum Shape {
        Circle { radius: f64 },
        Rect { width: f64, height: f64 },
    }

    fn area(shape: &Shape) -> f64 {
        match shape {
            Shape::Circle { radius } => std::f64::consts::PI * radius * radius,
            Shape::Rect { width, height } => width * height,
        }
    }

    println!("{:.2}", area(&Shape::Rect { width: 2.0, height: 3.0 }));
    println!("{:.2}", area(&Shape::Circle { radius: 1.0 }));
    let values = [1, 2, 3, 4];
    if let [first, .., last] = values {
        println!("{} {}", first, last);
    }
}
