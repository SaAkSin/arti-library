fn main() {
    let mut parcels = 3;
    let selected = &mut parcels;
    *selected += 2;
    println!("{}", *selected);
}
