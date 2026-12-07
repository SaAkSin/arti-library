fn trace(original: fn(u32) -> u32) -> impl Fn(u32) -> u32 {
    move |value| {
        println!("기록 시작");
        let result = original(value);
        println!("기록 종료");
        result
    }
}

fn double(value: u32) -> u32 {
    value * 2
}

fn main() {
    let decorated = trace(double);
    println!("원본: {}", double(21));
    let result = decorated(21);
    println!("감싼 결과: {}", result);
}
