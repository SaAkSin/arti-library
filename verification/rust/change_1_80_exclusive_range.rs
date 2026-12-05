fn grade(score: u32) -> &'static str {
    match score {
        90..=100 => "A",
        80..90 => "B",
        _ => "C",
    }
}

fn main() {
    println!("{} {} {}", grade(95), grade(89), grade(90));
}
