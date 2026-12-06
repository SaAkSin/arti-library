var stock = [
    { room: "north", count: 4 },
    { room: "east", count: 0 },
    { room: "south", count: 3 },
];
var available = stock.filter((entry) => entry.count > 0);
console.log(available.map((entry) => entry.room).join(","));
