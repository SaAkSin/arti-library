trait Parent<'a>: 'a {}
trait Child<'a>: Parent<'a> {}
fn main() {}
