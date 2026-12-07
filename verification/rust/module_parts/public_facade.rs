mod internal {
    pub fn label() -> &'static str {
        "배송표"
    }
}

pub use self::internal::label;
