fn main() {
    let n = 3;
    let label = match n {
        x if x < 0 => "음수",
        x if x >= 0 => "0 이상",
    };
    println!("{}", label);
}
