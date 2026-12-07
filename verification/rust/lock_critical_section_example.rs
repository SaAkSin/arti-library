use std::sync::{Arc, Barrier, Mutex};
use std::thread;

fn main() {
    let totals = Arc::new(Mutex::new((0, 0)));
    let gate = Arc::new(Barrier::new(3));
    let mut workers = Vec::new();
    for quantity in [2, 3].iter().copied() {
        let totals = Arc::clone(&totals);
        let gate = Arc::clone(&gate);
        workers.push(thread::spawn(move || {
            gate.wait();
            for _ in 0..20 {
                let mut totals = totals.lock().unwrap();
                totals.0 += 1;
                totals.1 += quantity;
            }
        }));
    }

    gate.wait();
    for work in workers {
        work.join().unwrap();
    }
    let totals = totals.lock().unwrap();
    println!("접수 {}", totals.0);
    println!("합계 {}", totals.1);
}
