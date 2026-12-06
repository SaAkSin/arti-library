fn add_mark(batch: Option<Vec<u8>>) -> Option<usize> {
    batch.map(|mut marks| {
        marks.push(1);
        marks.len()
    })
}

fn add_mark_default() -> Option<usize> {
    add_mark(Some(Vec::new()))
}

fn main() {
    println!("{:?} {:?} {:?}", add_mark_default(), add_mark_default(), add_mark(None));
}
