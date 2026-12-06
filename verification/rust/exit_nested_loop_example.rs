fn main() {
    'rows: for row in 1..3 {
        for seat in 1..4 {
            println!("{}:{}", row, seat);
            if row == 1 && seat == 2 {
                break 'rows;
            }
        }
    }
    println!("반복 다음");
}
