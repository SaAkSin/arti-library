use std::future::Future;
use std::task::Context;

fn observe(
    context: &mut Context<'_>,
    north: impl Future<Output = Result<&'static str, &'static str>>,
    south: impl Future<Output = Result<&'static str, &'static str>>,
) {
    let mut north = Box::pin(north);
    let mut south = Box::pin(south);
    assert!(north.as_mut().poll(context).is_pending());
    println!("북쪽 대기");
    println!("남쪽 {:?}", south.as_mut().poll(context));
    println!("북쪽 {:?}", north.as_mut().poll(context));
}

use fixture_aux::{pause_once, thread_waker};

fn main() {
    let waker = thread_waker();
    let mut context = Context::from_waker(&waker);
    let north = async {
        pause_once().await;
        Ok("완료")
    };
    let south = async { Err("실패") };
    observe(&mut context, north, south);
}
