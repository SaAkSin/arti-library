#[cfg(target_has_atomic_primitive_alignment = "ptr")]
const NATIVE_COUNTER_ALIGNMENT: bool = true;

fn main() {
    let _ = NATIVE_COUNTER_ALIGNMENT;
}
