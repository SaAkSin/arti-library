function describeEntry(entryValue: string | number): string {
  if (typeof entryValue === "string") {
    return entryValue.toUpperCase();
  } else {
    return entryValue.toFixed(1);
  }
}

console.log(describeEntry("ready"), describeEntry(7));
