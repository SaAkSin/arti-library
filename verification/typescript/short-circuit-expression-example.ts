function scanLabel(): string {
  console.log("스캔");
  return "라벨";
}

const available = false;
console.log(available && scanLabel());
console.log(!available || scanLabel());
console.log(available || scanLabel());
