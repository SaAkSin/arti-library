fn main() {
    let add = async |a: i32, b: i32| a + b;
    let _future = add(1, 2);
    println!("만듦");
}
