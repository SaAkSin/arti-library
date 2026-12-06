struct Label {
    code: &'static str,
}

fn revise_label(mut copies: u32, label: &mut Label) {
    copies += 1;
    label.code = "수정";
    println!("{}:{}", copies, label.code);
}

fn main() {
    let copies = 2;
    let mut label = Label { code: "원본" };
    revise_label(copies, &mut label);
    println!("{}:{}", copies, label.code);
}
