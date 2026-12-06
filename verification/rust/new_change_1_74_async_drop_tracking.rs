#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

fn check(_: impl Send) {}
async fn publish() {
    let stamp = std::rc::Rc::new(3);
    drop(stamp);
    std::future::ready(()).await;
}
fn main() { check(publish()); }
