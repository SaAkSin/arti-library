use std::sync::atomic::{AtomicUsize, Ordering};
use std::sync::{Arc, Barrier};
use std::thread;

fn main() {
    let total = Arc::new(AtomicUsize::new(0));
    let gate = Arc::new(Barrier::new(3));
    let mut workers = Vec::new();
    for _ in 0..2 {
        let total = Arc::clone(&total);
        let gate = Arc::clone(&gate);
        workers.push(thread::spawn(move || {
            gate.wait();
            (0..20).map(|_| total.fetch_add(1, Ordering::Relaxed)).collect::<Vec<_>>()
        }));
    }

    gate.wait();
    let mut previous = Vec::new();
    for work in workers {
        previous.extend(work.join().unwrap());
    }
    previous.sort_unstable();
    assert_eq!(previous, (0..40).collect::<Vec<_>>());
    println!("접수 {}", previous.len());
    println!("최종 값 {}", total.load(Ordering::Relaxed));
}
