struct Frame<const N: usize>([u8; N]);

fn count_pair(frame: Frame<2>) -> usize {
    frame.0.len()
}

fn main() {
    let pair = Frame([8, 9, 10]);
    println!("{}", count_pair(pair));
}
