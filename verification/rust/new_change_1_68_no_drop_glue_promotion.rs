struct Ticket;
impl Drop for Ticket { fn drop(&mut self) {} }
fn main() {}
