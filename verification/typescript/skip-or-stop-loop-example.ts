for (const ticket of [1, 2, 3, 4, 5]) {
  if (ticket === 2) {
    continue;
  }
  if (ticket === 4) {
    break;
  }
  console.log(ticket);
}
console.log("반복 끝");
