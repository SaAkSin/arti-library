fn main() {
    for code in [200, 201, 404, 500] {
        let label = match code {
            200 | 201 => "ok",
            404 => "missing",
            _ => "other",
        };
        println!("{}", label);
    }
}
