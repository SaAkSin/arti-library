var missingValues: (string | number | boolean | null | undefined)[] = [null, undefined, "", 0, false];
for (var index = 0; index < missingValues.length; index += 1) {
  var currentValue = missingValues[index];
  if (currentValue === null || currentValue === undefined) {
    console.log("missing");
  } else {
    console.log("present");
  }
}
