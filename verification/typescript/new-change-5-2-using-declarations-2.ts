async function flush() {
    await using handle = { async [Symbol.asyncDispose]() { console.log("마감"); } };
    console.log("쓰기");
}
void flush();
