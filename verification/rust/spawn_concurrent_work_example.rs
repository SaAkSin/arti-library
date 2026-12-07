use std::sync::{Arc, Barrier};
use std::thread;

fn main() {
    let gate = Arc::new(Barrier::new(3));
    let mut workers = Vec::new();
    for region in ["북쪽", "남쪽"].iter().copied() {
        let gate = Arc::clone(&gate);
        workers.push(thread::spawn(move || {
            gate.wait();
            region
        }));
    }
    gate.wait();
    println!("준비 {}", workers.len());
    let mut ready: Vec<_> = workers.into_iter().map(|work| work.join().unwrap()).collect();
    ready.sort_unstable();
    println!("완료 {} {}", ready.len(), ready.join(" "));
}
