fn first_field<'a>(record: &'a str) -> &'a str {
    record.split(',').next().unwrap_or("")
}

fn main() {
    let record = String::from("북쪽,21");
    {
        let field = first_field(&record);
        println!("대여: {}", field);
    }
    println!("원본: {}", record);
}
