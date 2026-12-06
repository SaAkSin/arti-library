function countTickets(...groups: number[]) {
  var total = 0;
  for (var index = 0; index < groups.length; index++) {
    total += groups[index];
  }
  return total;
}

console.log(countTickets(), countTickets(3), countTickets(3, 5));
