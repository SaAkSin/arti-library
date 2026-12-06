struct Labels {
    next: u8,
}

impl Iterator for Labels {
    type Item = u8;

    fn next(&mut self) -> Option<u8> {
        if self.next > 2 {
            return None;
        }
        let current = self.next;
        self.next += 1;
        Some(current)
    }
}

impl Drop for Labels {
    fn drop(&mut self) {
        println!("정리");
    }
}

fn main() {
    let mut rows = Labels { next: 1 };
    println!("첫 값 {}", rows.next().unwrap());
    drop(rows);
    println!("호출자 종료");
}
