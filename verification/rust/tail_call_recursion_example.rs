fn sum_rows_tail(left: u32, total: u32) -> u32 {
    if left == 0 {
        return total;
    }
    sum_rows_tail(left - 1, total + left)
}

fn sum_rows_loop(mut left: u32, mut total: u32) -> u32 {
    while left > 0 {
        total += left;
        left -= 1;
    }
    total
}

fn main() {
    println!("{} {} {}", sum_rows_tail(0, 3), sum_rows_tail(4, 3), sum_rows_loop(4, 3));
}
