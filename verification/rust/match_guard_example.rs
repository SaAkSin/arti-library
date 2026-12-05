fn main() {
    for n in [-3, 0, 4, 7] {
        let label = match n {
            0 => "영",
            x if x < 0 => "음수",
            x if x % 2 == 0 => "양의 짝수",
            _ => "양의 홀수",
        };
        println!("{}", label);
    }
}
