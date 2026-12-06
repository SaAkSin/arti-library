fn main() {
    let charges = [4, 3, 2];
    let empty: [i32; 0] = [];
    let total = charges.iter().fold(10, |balance, charge| balance + charge);
    let starting = empty.iter().fold(10, |balance, charge| balance + charge);

    println!("{} {}", total, starting);
}
