fn count_crates(remaining: u32) -> u32 {
    if remaining == 0 {
        return 0;
    }
    1 + count_crates(remaining - 1)
}

fn main() {
    println!("{} {}", count_crates(0), count_crates(4));
}
