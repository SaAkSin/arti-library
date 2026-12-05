fn main() {
    enum Light {
        Red,
        Yellow,
        Green,
    }

    fn next(light: Light) -> Light {
        match light {
            Light::Red => Light::Green,
            Light::Green => Light::Yellow,
            Light::Yellow => Light::Red,
        }
    }

    let mut light = Light::Red;
    for _ in 0..3 {
        light = next(light);
    }
    println!("{}", matches!(light, Light::Red));
}
