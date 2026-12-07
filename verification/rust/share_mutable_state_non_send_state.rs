use std::cell::RefCell;
use std::rc::Rc;
use std::thread;

fn main() {
    let local = Rc::new(RefCell::new(0));
    thread::spawn(move || *local.borrow_mut() = 21).join().unwrap();
}
