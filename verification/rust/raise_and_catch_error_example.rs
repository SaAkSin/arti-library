use std::panic;

fn read_manifest(available: bool) -> &'static str {
    if !available {
        panic!("목록 없음");
    }
    "읽기 완료"
}

fn main() {
    let old_hook = panic::take_hook();
    panic::set_hook(Box::new(|_| {}));
    for available in [true, false].iter().copied() {
        match panic::catch_unwind(|| read_manifest(available)) {
            Ok(text) => println!("{}", text),
            Err(_) => println!("패닉 경계에서 감지"),
        }
    }
    panic::set_hook(old_hook);
}
