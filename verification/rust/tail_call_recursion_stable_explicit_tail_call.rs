fn sum_rows(left: u32, total: u32) -> u32 {
    if left == 0 {
        return total;
    }
    become sum_rows(left - 1, total + left);
}

fn main() {
    println!("{}", sum_rows(4, 3));
}
