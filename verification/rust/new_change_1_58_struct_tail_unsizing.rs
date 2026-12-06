#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

struct Shelf<Label, Contents: ?Sized + 'static>(Label, Packet<Label, Contents>);
struct Packet<Label, Contents: ?Sized>(Label, Contents);
fn main() {
    let values: Shelf<u8, [u16; 2]> = Shelf(3, Packet(6, [8, 9]));
    let view: &Shelf<u8, [u16]> = &values;
    println!("{}", view.1.1.len());
}
