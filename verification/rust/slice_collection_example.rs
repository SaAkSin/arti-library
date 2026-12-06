fn main() {
    let mut queue = ["A", "B", "C", "D"];
    {
        let window = &mut queue[1..3];
        window[0] = "X";
        println!("{:?}", window);
    }
    println!("{:?}", queue);
    println!("{:?} {:?}", queue.get(3..3), queue.get(3..5));
}
