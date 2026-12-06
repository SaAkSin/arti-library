macro_rules! ticket { ($item:stmt) => { $item }; }
fn main() { ticket!(let _ = 4); }
