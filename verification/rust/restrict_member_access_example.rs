mod storage {
    pub struct Locker {
        contents: u32,
    }

    impl Locker {
        pub fn new(contents: u32) -> Self {
            Locker { contents: contents }
        }

        pub fn stock(&self) -> u32 {
            self.contents
        }
    }
}

fn main() {
    let locker = storage::Locker::new(4);
    println!("{}", locker.stock());
}
