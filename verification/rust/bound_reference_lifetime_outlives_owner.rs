fn first_field<'a>(record: &'a str) -> &'a str {
    record.split(',').next().unwrap_or("")
}

fn main() {
    let field;
    {
        let record = String::from("북쪽,21");
        field = first_field(&record);
    }
    println!("{}", field);
}
