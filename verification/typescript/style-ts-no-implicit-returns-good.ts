function sign(n: number): string {
  if (n < 0) {
    return "음수";
  }
  return "0 이상";
}

console.log(sign(1));
