enum TrafficLight {
    Red,
    Green,
}

fn main() {
    for light in [TrafficLight::Red, TrafficLight::Green] {
        match light {
            TrafficLight::Red => println!("멈춤"),
            TrafficLight::Green => println!("출발"),
        }
    }
}
