fn main() {
    for ticket in 1..6 {
        if ticket == 2 {
            continue;
        }
        if ticket == 4 {
            break;
        }
        println!("{}", ticket);
    }
    println!("반복 끝");
}
