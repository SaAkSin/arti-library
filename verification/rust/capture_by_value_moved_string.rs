fn main() {
    let name = String::from("flow");
    let greet = move || println!("{}", name);
    greet();
    println!("{}", name);
}
