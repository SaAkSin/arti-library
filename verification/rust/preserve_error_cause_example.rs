use std::error::Error;
use std::fmt;
use std::num::ParseIntError;

#[derive(Debug)]
struct BatchError {
    source: ParseIntError,
}

impl fmt::Display for BatchError {
    fn fmt(&self, formatter: &mut fmt::Formatter) -> fmt::Result {
        write!(formatter, "묶음 읽기 실패")
    }
}

impl Error for BatchError {
    fn source(&self) -> Option<&(dyn Error + 'static)> {
        Some(&self.source)
    }
}

fn load_batch(raw: &str) -> Result<u32, BatchError> {
    raw.parse::<u32>().map_err(|source| BatchError { source })
}

fn main() {
    let wrapped = load_batch("unknown").unwrap_err();
    let original = wrapped.source().expect("변환 오류 원인");
    println!("{}", wrapped);
    println!("{}", original);
    println!("{}", original.is::<ParseIntError>());
}
