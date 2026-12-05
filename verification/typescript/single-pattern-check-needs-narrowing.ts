type Result = { ok: true; value: number } | { ok: false; error: string };

function show(result: Result): string {
  return `받은 값 ${result.value}`;
}

console.log(show({ ok: true, value: 1 }));
