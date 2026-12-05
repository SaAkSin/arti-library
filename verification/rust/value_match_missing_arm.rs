fn main() {
    let code = 404;
    let label = match code {
        200 | 201 => "ok",
        404 => "missing",
    };
    println!("{}", label);
}
