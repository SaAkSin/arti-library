struct Pickup {
    branch: &'static str,
    locker: u32,
}

struct Delivery {
    street: &'static str,
    floor: u32,
}

enum Route {
    Pickup(Pickup),
    Delivery(Delivery),
}

fn destination(route: Route) -> String {
    match route {
        Route::Pickup(value) => format!("{}/{}", value.branch, value.locker),
        Route::Delivery(value) => format!("{}/{}", value.street, value.floor),
    }
}

fn main() {
    let pickup = Route::Pickup(Pickup { branch: "서관", locker: 7 });
    let delivery = Route::Delivery(Delivery { street: "북로", floor: 2 });
    println!("{} {}", destination(pickup), destination(delivery));
}
