rows: for (let row = 1; row <= 2; row++) {
  for (let seat = 1; seat <= 3; seat++) {
    console.log(row + ":" + seat);
    if (row === 1 && seat === 2) {
      break rows;
    }
  }
}
console.log("반복 다음");
