function check(value: unknown): string[] {
  const seen: string[] = [];
  switch (value) {
    case 200:
      seen.push("200");
    case 201:
      seen.push("201");
      break;
    default:
      seen.push("default");
  }
  return seen;
}

console.log(check("200").join(","));
console.log(check(200).join(","));
