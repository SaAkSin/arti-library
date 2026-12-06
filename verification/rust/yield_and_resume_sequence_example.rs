struct Labels {
    slot: u8,
}

impl Iterator for Labels {
    type Item = String;

    fn next(&mut self) -> Option<String> {
        if self.slot > 7 {
            return None;
        }
        let label = format!("D{}", self.slot);
        self.slot += 3;
        Some(label)
    }
}

fn main() {
    let mut rows = Labels { slot: 4 };
    println!("{}", rows.next().unwrap());
    println!("{}", rows.next().unwrap());
    println!("{:?}", rows.next());
}
