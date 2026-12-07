use std::sync::mpsc;
use std::thread;

fn main() {
    let (send, receive) = mpsc::sync_channel(0);
    let mut workers = Vec::new();
    for (region, count) in [("북쪽", 2), ("남쪽", 3)].iter().copied() {
        let send = send.clone();
        workers.push(thread::spawn(move || send.send((region, count)).unwrap()));
    }
    drop(send);

    let mut records: Vec<_> = receive.iter().collect();
    for work in workers {
        work.join().unwrap();
    }
    records.sort_unstable();
    let count: i32 = records.iter().map(|record| record.1).sum();
    println!("접수 {}", records.len());
    println!("합계 {}", count);
}
