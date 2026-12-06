enum Entry { Visible(u8), Empty }
fn main() { let _ = matches!(Entry::Empty, Entry::Empty); }
