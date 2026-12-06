use std::ops::Add;

struct Weight(u32);

impl Weight {
    fn plus(self, other: Weight) -> Weight {
        Weight(self.0 + other.0)
    }
}

impl Add for Weight {
    type Output = Weight;

    fn add(self, other: Weight) -> Self::Output {
        self.plus(other)
    }
}

fn main() {
    let via_operator = Weight(250) + Weight(90);
    let via_method = Weight(250).plus(Weight(90));
    println!("{} {}", via_operator.0, via_method.0);
}
