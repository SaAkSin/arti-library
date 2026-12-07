enum Label {
    Text(String),
    Code(u32),
}

fn describe(value: Label) -> String {
    match value {
        Label::Text(text) => text,
        Label::Code(code) => code.to_string(),
    }
}

trait Labelled {
    fn label(&self) -> &str;
}

trait Priced {
    fn cents(&self) -> u32;
}

struct Coffee;

impl Labelled for Coffee {
    fn label(&self) -> &str {
        "원두"
    }
}

impl Priced for Coffee {
    fn cents(&self) -> u32 {
        500
    }
}

fn pack<T: Labelled + Priced>(item: T) -> String {
    format!("{} {}", item.label(), item.cents())
}

fn main() {
    println!("{}", describe(Label::Text("차".to_owned())));
    println!("{}", describe(Label::Code(500)));
    struct Note;
    impl Labelled for Note { fn label(&self) -> &str { "차" } }
    println!("{}", pack(Note));
}
