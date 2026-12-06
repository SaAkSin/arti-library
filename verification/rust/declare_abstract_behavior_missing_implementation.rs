trait Route {
    fn destination(&self) -> &'static str;
}

struct LocalRoute;
impl Route for LocalRoute {}

fn main() {}
