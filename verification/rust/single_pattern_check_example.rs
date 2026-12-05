fn main() {
    let values = [3, 4, 5];
    if let Some(n) = values.iter().find(|v| *v % 2 == 0) {
        println!("짝수 {}", n);
    } else {
        println!("짝수 없음");
    }
}
