fn main() {
    let mut first = 3;
    let mut other = 5;
    let selected = &mut first;
    println!("{}", selected);
    selected = &mut other;
    println!("{}", selected);
}
