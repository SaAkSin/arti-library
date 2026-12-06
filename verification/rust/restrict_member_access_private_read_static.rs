mod storage {
    pub struct Locker {
        contents: u32,
    }

    impl Locker {
        pub fn new() -> Self {
            Self { contents: 4 }
        }
    }
}

fn main() {
    let locker = storage::Locker::new();
    println!("{}", locker.contents);
}
