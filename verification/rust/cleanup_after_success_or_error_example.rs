use std::panic;

struct ReadGuard(&'static str);

impl Drop for ReadGuard {
    fn drop(&mut self) {
        println!("닫음: {}", self.0);
    }
}

fn read_batch(read_fails: bool) -> Result<u32, &'static str> {
    let _handle = ReadGuard("반환 경로");
    if read_fails {
        return Err("읽기 실패");
    }
    Ok(4)
}

fn main() {
    println!("{:?}", read_batch(false));
    println!("{:?}", read_batch(true));
    let old_hook = panic::take_hook();
    panic::set_hook(Box::new(|_| {}));
    let unwound = panic::catch_unwind(|| {
        let _handle = ReadGuard("언와인딩 경로");
        panic!("중단");
    });
    panic::set_hook(old_hook);
    println!("패닉 감지: {}", unwound.is_err());
}
