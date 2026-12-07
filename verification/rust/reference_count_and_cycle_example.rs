use std::cell::RefCell;
use std::rc::Rc;

#[derive(Default)]
struct Station {
    partner: RefCell<Option<Rc<Station>>>,
}

fn main() {
    let east = Rc::new(Station::default());
    let west = Rc::new(Station::default());
    *east.partner.borrow_mut() = Some(Rc::clone(&west));
    *west.partner.borrow_mut() = Some(Rc::clone(&east));
    let observer = Rc::downgrade(&east);

    drop(east);
    drop(west);
    println!("순환 남음: {}", observer.upgrade().is_some());
    if let Some(east) = observer.upgrade() {
        drop(east.partner.borrow_mut().take());
    }
    println!("순환 정리: {}", observer.upgrade().is_none());
}
