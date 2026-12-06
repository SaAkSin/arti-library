function label(state: string): string {
  console.log(state);
  return state;
}

const available = true;
const chosen = available ? label("준비") : label("대기");
console.log("[" + chosen + "]");
