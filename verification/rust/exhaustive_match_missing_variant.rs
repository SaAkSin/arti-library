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
        }
    }

    let _ = next(Light::Red);
}
