fn count() -> i32 {
    7
}

fn main() {
    let preserved = { count() };
    let discarded = { count(); };
    println!("{} {:?}", preserved, discarded);
}
