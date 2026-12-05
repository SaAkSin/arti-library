fn main() {
    let lengths: Vec<usize> = vec!["a", "bb", "ccc"].into_iter().map(str::len).collect();
    println!("{:?}", lengths); // [1, 2, 3]
}
