use std::future::Future;

async fn collect(
    source: impl Future<Output = Result<u32, &'static str>>,
) -> Result<u32, &'static str> {
    println!("측정 대기");
    let value = source.await?;
    Ok(value + 1)
}

use fixture_aux::{block_on, pause_once};

async fn reading(available: bool) -> Result<u32, &'static str> {
    pause_once().await;
    println!("준비 신호");
    if available {
        Ok(21)
    } else {
        Err("측정값 없음")
    }
}

fn main() {
    let operation = collect(reading(true));
    println!("실행 요청");
    println!("{:?}", block_on(operation));
    println!("{:?}", block_on(collect(reading(false))));
}
