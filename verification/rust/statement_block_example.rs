fn main() {
    let label = "바깥";
    {
        let label = "안쪽";
        let count = 4;
        println!("{} {}", label, count);
    }
    println!("{}", label);
}
