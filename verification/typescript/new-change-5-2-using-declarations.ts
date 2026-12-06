function openLocker() { return { [Symbol.dispose]() { console.log("잠금 해제"); } }; }
{
    using locker = openLocker();
    console.log("조회");
}
