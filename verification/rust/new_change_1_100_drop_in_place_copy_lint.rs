fn main() {
    let mut count = 4_u32;
    unsafe {
        core::ptr::drop_in_place(&raw mut count);
    }
}
