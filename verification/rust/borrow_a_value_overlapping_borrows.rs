fn main() {
    let mut label = String::from("B");
    let shared = &label;
    let edit = &mut label;
    edit.push('!');
    println!("{}", shared);
}
