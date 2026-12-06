fn labels_for(boxes: i32) -> i32 {
    boxes * 2
}

fn main() {
    println!("{} {}", labels_for(3), labels_for(5));
}
