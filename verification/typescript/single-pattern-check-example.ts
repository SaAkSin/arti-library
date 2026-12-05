type Result = { ok: true; value: number } | { ok: false; error: string };

function show(result: Result): string {
  if (result.ok) {
    return `받은 값 ${result.value}`;
  }
  return `실패: ${result.error}`;
}

console.log(show({ ok: true, value: 42 }));
console.log(show({ ok: false, error: "시간 초과" }));
