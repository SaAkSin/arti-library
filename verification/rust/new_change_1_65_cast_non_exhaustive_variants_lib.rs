#[repr(u8)]
pub enum Entry {
    #[non_exhaustive]
    Record = 4,
    Summary = 9,
}
pub fn entry() -> Entry { Entry::Record }
