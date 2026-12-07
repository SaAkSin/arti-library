// 라이브러리는 pub use self::internal::label;로 외부 경로를 정합니다.
extern crate fixture_aux;
use fixture_aux::label;

fn main() {
    println!("{}", label());
}
