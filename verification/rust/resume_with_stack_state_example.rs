use std::future::Future;
use std::pin::Pin;
use std::sync::Arc;
use std::task::{Context, Poll, Wake, Waker};

struct PauseOnce(bool);

impl Future for PauseOnce {
    type Output = ();

    fn poll(mut self: Pin<&mut Self>, cx: &mut Context<'_>) -> Poll<()> {
        if self.0 {
            return Poll::Ready(());
        }
        self.0 = true;
        cx.waker().wake_by_ref();
        Poll::Pending
    }
}

struct ManualWake;

impl Wake for ManualWake {
    fn wake(self: Arc<Self>) {}
}

async fn read_area(prefix: &str) -> String {
    let area = String::from("B");
    PauseOnce(false).await;
    format!("{}{}", prefix, area)
}

async fn label_flow() -> String {
    let prefix = String::from("D");
    let ending = String::from(":완료");
    let label = read_area(&prefix).await;
    label + &ending
}

fn main() {
    let mut operation = Box::pin(label_flow());
    let waker = Waker::from(Arc::new(ManualWake));
    let mut context = Context::from_waker(&waker);
    println!("{:?}", operation.as_mut().poll(&mut context));
    println!("{:?}", operation.as_mut().poll(&mut context));
}
