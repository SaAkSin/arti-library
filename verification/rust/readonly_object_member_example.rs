mod shipping {
    use std::cell::Cell;

    pub struct Bin {
        pub stock: Cell<u32>,
    }

    pub struct Parcel {
        bin: Bin,
    }

    impl Parcel {
        pub fn new(stock: u32) -> Self {
            Self { bin: Bin { stock: Cell::new(stock) } }
        }

        pub fn bin(&self) -> &Bin {
            &self.bin
        }
    }
}

fn main() {
    let parcel = shipping::Parcel::new(2);
    let bin = parcel.bin();
    bin.stock.set(bin.stock.get() + 1);
    println!("{}", bin.stock.get());
}
