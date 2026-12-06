type Outcome<T> = { ok: true; value: T } | { ok: false; error: string };

function continueSuccess<A, B>(result: Outcome<A>, next: (value: A) => Outcome<B>): Outcome<B> {
    return result.ok ? next(result.value) : result;
}

function reserve(count: number): Outcome<number> {
    return count > 2 ? { ok: false, error: "재고 부족" } : { ok: true, value: count };
}

var labels = 0;
function label(count: number): Outcome<string> {
    labels += 1;
    return { ok: true, value: "묶음 " + count };
}

function show(start: Outcome<number>): void {
    var result = continueSuccess(continueSuccess(start, reserve), label);
    console.log(result.ok ? result.value : result.error, labels);
}

show({ ok: true, value: 2 });
show({ ok: true, value: 3 });
show({ ok: false, error: "주문 없음" });
