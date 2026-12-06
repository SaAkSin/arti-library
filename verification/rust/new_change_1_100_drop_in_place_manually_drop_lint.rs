fn main() {
    let mut cached = core::mem::ManuallyDrop::new(String::from("pending"));
    unsafe {
        core::ptr::drop_in_place(&raw mut cached);
    }
}
