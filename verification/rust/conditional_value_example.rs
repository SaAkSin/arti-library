fn label(state: &str) -> &str {
    println!("{}", state);
    state
}

fn main() {
    let available = true;
    let state = if available {
        label("준비")
    } else {
        label("대기")
    };
    println!("[{}]", state);
}
