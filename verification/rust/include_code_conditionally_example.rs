#[cfg(feature = "diagnostics")]
fn report() -> &'static str {
    "진단 빌드"
}

#[cfg(not(feature = "diagnostics"))]
fn report() -> &'static str {
    "기본 빌드"
}

#[cfg(feature = "diagnostics")]
fn diagnostics_available() {}

fn main() {
    #[cfg(feature = "diagnostics")]
    diagnostics_available();
    println!("{}", report());
}
