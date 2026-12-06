use std::collections::BTreeMap;

fn main() {
    let mut routes = BTreeMap::new();
    routes.insert("west", Some(4));
    routes.insert("east", None);
    routes.insert("west", Some(8));

    println!("{:?}", routes.keys().collect::<Vec<_>>());
    println!("{:?} {:?} {:?}", routes.get("west"), routes.get("east"), routes.get("unknown"));
}
