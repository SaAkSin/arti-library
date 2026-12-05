enum traffic_light {
    red,
    green,
}

fn main() {
    for light in [traffic_light::red, traffic_light::green] {
        match light {
            traffic_light::red => println!("멈춤"),
            traffic_light::green => println!("출발"),
        }
    }
}
