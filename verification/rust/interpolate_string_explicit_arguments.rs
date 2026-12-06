fn main() {
    let category = "검수";
    let labels_per_box = 4;
    let summary = format!("{} 라벨: {} 장", category, 3 * labels_per_box);
    println!("{}", summary);
}
