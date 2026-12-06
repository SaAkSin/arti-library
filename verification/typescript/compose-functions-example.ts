function compose<A, B, C>(first: (value: A) => B, second: (value: B) => C): (value: A) => C {
    return (value: A) => second(first(value));
}

var makeLabel = compose(
    (input: string) => input.trim().toLowerCase(),
    (input: string) => "[" + input + "]",
);

console.log(makeLabel("  NAVY  "), makeLabel(" RUST "));
