struct Sample(Vec<u8>);

impl Drop for Sample {
    fn drop(&mut self) {
        println!("소멸 경로: {}", self.0.len());
    }
}

fn main() {
    {
        let measurement = Sample(vec![21, 23]);
        println!("사용 중: {}", measurement.0.len());
    }
    println!("범위 종료");
}
