fn audit<T>(entry: T)
where
    T: Copy + Send,
{
    let _ = entry;
}

fn main() {}
