trait HasCode {
    fn code(&self) -> &'static str;
}

trait Tagged: HasCode {
    fn tag(&self) -> String {
        format!("[{}]", self.code())
    }

    fn file_label(&self) -> String {
        format!("보관 {}", self.tag())
    }
}

impl<T: HasCode> Tagged for T {}

struct Desk;

impl HasCode for Desk {
    fn code(&self) -> &'static str {
        "D4"
    }
}

struct Locker;

impl HasCode for Locker {
    fn code(&self) -> &'static str {
        "L7"
    }
}

fn main() {
    println!("{} {}", Desk.file_label(), Locker.file_label());
}
