fn inspect(label: &str) -> usize {
    label.len()
}

fn edit(label: &mut String) {
    label.push('!');
}

fn main() {
    let mut label = String::from("B");
    println!("읽기: {}", inspect(&label));
    edit(&mut label);
    println!("원본: {}", label);
}
