#[derive(Debug)]
enum ReadFailure {
    MissingLabel,
    Unavailable,
}

fn recover_known(reading: Result<u32, ReadFailure>) -> Result<u32, ReadFailure> {
    match reading {
        Err(ReadFailure::MissingLabel) => Ok(0),
        other => other,
    }
}

fn main() {
    println!("{:?}", recover_known(Ok(4)));
    println!("{:?}", recover_known(Err(ReadFailure::MissingLabel)));
    println!("{:?}", recover_known(Err(ReadFailure::Unavailable)));
}
