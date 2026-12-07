type Reading = { count: number };
function observe(view: Readonly<Reading>): number {
    return view.count;
}

const owner: Reading = { count: 21 };
console.log("조회:", observe(owner));
owner.count = 23;
console.log("원본:", owner.count);
