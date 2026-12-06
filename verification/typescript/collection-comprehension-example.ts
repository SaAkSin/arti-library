const counts = [3, 8, 5, 12];
const selected = counts.filter(count => count >= 8).map(count => count * 2);
console.log(selected.join(","));
console.log(counts.join(","), JSON.stringify(counts.filter(count => count > 20)));
