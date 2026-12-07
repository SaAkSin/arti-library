use std::future::{pending, Future};
use std::task::Context;

struct Cleanup;

impl Drop for Cleanup {
    fn drop(&mut self) {
        println!("정리");
    }
}

async fn hold() {
    let _cleanup = Cleanup;
    println!("대기");
    pending::<()>().await;
    println!("작업 완료");
}

fn cancel(context: &mut Context<'_>) {
    let mut operation = Box::pin(hold());
    assert!(operation.as_mut().poll(context).is_pending());
    println!("취소 요청");
    drop(operation);
    println!("취소 확인");
}

fn main() {
    let waker = fixture_aux::thread_waker();
    let mut context = Context::from_waker(&waker);
    cancel(&mut context);
}
