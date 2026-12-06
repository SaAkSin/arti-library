fn main() {
    let supplies = ["봉투", "끈"];
    for (index, supply) in supplies.iter().enumerate() {
        println!("{}:{}", index, supply);
    }
}
