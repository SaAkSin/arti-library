fn count_tickets(groups: &[u32]) -> u32 {
    let mut total = 0;
    for count in groups {
        total += *count;
    }
    total
}

fn main() {
    println!("{} {} {}", count_tickets(&[]), count_tickets(&[3]), count_tickets(&[3, 5]));
}
