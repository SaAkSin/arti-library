fn label(code: u16) -> &'static str {
    match code {
        200 | 201 => "ok",
        404 => "missing",
        _ => "other",
    }
}

fn main() {
    println!("{}", label(404));
}
