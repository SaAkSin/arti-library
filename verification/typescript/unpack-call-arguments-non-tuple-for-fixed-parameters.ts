function seatLabel(row: string, seat: number): string {
  return row + "-" + seat;
}

var position: (string | number)[] = ["B", 4];
console.log(seatLabel(...position));
