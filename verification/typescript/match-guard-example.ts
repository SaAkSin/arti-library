function label(n: number): string {
  if (n === 0) {
    return "영";
  } else if (n < 0) {
    return "음수";
  } else if (n % 2 === 0) {
    return "양의 짝수";
  }
  return "양의 홀수";
}

console.log([-3, 0, 4, 7].map(label).join(","));
