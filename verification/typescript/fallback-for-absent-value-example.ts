function reserveValue(): string {
  console.log("대체");
  return "미정";
}

for (const value of [0, "", false, null, undefined]) {
  console.log(JSON.stringify(value ?? reserveValue()));
}
