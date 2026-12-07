#[deprecated(note = "새 채널 사용")]
fn legacy_reading() -> u32 {
    21
}

#[allow(deprecated)]
fn main() {
    println!("함수 값: {}", legacy_reading());
}
