fn total_cost(price: i32, quantity: i32, delivery: i32) -> i32 {
    price * quantity + delivery
}

fn curried_cost(price: i32) -> impl Fn(i32) -> Box<dyn Fn(i32) -> i32> {
    move |quantity| Box::new(move |delivery| total_cost(price, quantity, delivery))
}

fn main() {
    let quantity_for_five = curried_cost(5);
    println!("{} {}", quantity_for_five(3)(2), quantity_for_five(4)(2));
}
