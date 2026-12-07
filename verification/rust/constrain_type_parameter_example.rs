trait HasWeight {
    fn weight(&self) -> u32;
}

struct Package(u32);

impl HasWeight for Package {
    fn weight(&self) -> u32 {
        self.0
    }
}

fn shipping_weight<T>(item: T) -> u32
where
    T: HasWeight,
{
    item.weight()
}

fn main() {
    println!("{}", shipping_weight(Package(4)));
}
