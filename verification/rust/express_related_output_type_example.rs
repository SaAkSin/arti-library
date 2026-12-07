trait Sensor {
    type Output;
    fn read(&self) -> Self::Output;
}

struct Pulse;

impl Sensor for Pulse {
    type Output = u32;

    fn read(&self) -> Self::Output {
        73
    }
}

struct Door;

impl Sensor for Door {
    type Output = bool;

    fn read(&self) -> Self::Output {
        true
    }
}

fn poll<S: Sensor>(sensor: S) -> S::Output {
    sensor.read()
}

fn main() {
    let pulse: u32 = poll(Pulse);
    let open: bool = poll(Door);
    println!("{} {}", pulse, open);
}
