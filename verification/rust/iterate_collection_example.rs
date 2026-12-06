fn main() {
    let supplies = vec!["봉투", "끈"];
    for supply in &supplies {
        println!("{}", supply);
    }
    println!("남은 항목: {}", supplies.len());
}
