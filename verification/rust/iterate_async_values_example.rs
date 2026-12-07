use std::collections::VecDeque;
use std::future::Future;

struct Readings(VecDeque<u32>);

impl Readings {
    async fn next(&mut self, ready: impl Future<Output = ()>) -> Option<u32> {
        ready.await;
        self.0.pop_front()
    }
}

async fn consume<F: Future<Output = ()>>(mut source: Readings, mut next_ready: impl FnMut() -> F) {
    while let Some(value) = source.next(next_ready()).await {
        println!("수신 {}", value);
    }
    println!("종료");
}

use fixture_aux::{block_on, pause_once};

fn main() {
    let source = Readings(vec![21, 23].into_iter().collect());
    block_on(consume(source, || async {
        pause_once().await;
        println!("준비 신호");
    }));
}
