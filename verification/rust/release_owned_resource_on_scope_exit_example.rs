use std::env;
use std::fs::File;
use std::io::{self, Read};

struct FileLease(Option<File>);

impl Drop for FileLease {
    fn drop(&mut self) {
        drop(self.0.take());
        println!("반납");
    }
}

fn inspect(fail: bool) -> io::Result<()> {
    let path = env::current_exe().unwrap();
    let mut lease = FileLease(Some(File::open(path).unwrap()));
    let mut byte = [0];
    assert_eq!(lease.0.as_mut().unwrap().read(&mut byte).unwrap(), 1);
    println!("읽기 확인");
    if fail {
        return Err(io::Error::new(io::ErrorKind::Other, "작업 실패"));
    }
    Ok(())
}

fn main() {
    inspect(false).unwrap();
    println!("정상 종료");
    println!("오류 확인: {}", inspect(true).is_err());
}
