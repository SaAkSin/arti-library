use std::collections::BTreeMap;

fn main() {
    let mut steps = vec!["A", "B"];
    steps.extend(vec!["A"]);
    let mut options = BTreeMap::new();
    options.extend(vec![("mode", "draft"), ("limit", "3")]);
    options.extend(vec![("mode", "ready")]);

    println!("{:?}", steps);
    println!("{} {}", options["mode"], options["limit"]);
}
