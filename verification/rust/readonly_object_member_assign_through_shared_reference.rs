mod shipping {
    pub struct Parcel {
        bin: u32,
    }

    impl Parcel {
        pub fn new(bin: u32) -> Self {
            Self { bin }
        }

        pub fn bin(&self) -> &u32 {
            &self.bin
        }
    }
}

fn main() {
    let parcel = shipping::Parcel::new(2);
    *parcel.bin() = 0;
}
