struct Depot {
    code: &'static str,
}

struct Delivery {
    depot: Option<Depot>,
}

fn depot_code(delivery: Option<&Delivery>) -> Option<&'static str> {
    delivery
        .and_then(|item| item.depot.as_ref())
        .map(|depot| depot.code)
}

fn main() {
    let pending = Delivery { depot: None };
    let sent = Delivery {
        depot: Some(Depot { code: "N3" }),
    };
    println!(
        "{:?} {:?} {:?}",
        depot_code(None),
        depot_code(Some(&pending)),
        depot_code(Some(&sent))
    );
}
