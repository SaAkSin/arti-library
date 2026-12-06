#[allow(dead_code)]
trait Marker { fn label(); }
struct Area;
impl Marker for Area { fn label() {} }
fn main() {}
