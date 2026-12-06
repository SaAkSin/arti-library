const queue = [{ count: 3 }, { count: 4 }, { count: 5 }];
const windowRows = queue.slice(1, 2);
windowRows[0].count = 6;
windowRows.push({ count: 7 });
console.log(queue[1].count, queue.length, windowRows.length);
console.log(JSON.stringify(queue.slice(20, 21)));
