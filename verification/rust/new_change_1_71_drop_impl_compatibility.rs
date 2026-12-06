struct Envelope<T: Copy>(T);
impl<T: Copy> Drop for Envelope<T> { fn drop(&mut self) {} }
fn main() {}
