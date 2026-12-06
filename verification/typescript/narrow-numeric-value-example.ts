function toSignedByte(rawNumber: number): number | undefined {
  var integerValue = Math.trunc(rawNumber);
  if (!Number.isFinite(integerValue) || integerValue < -128 || integerValue > 127) {
    return undefined;
  }
  return integerValue;
}

console.log(toSignedByte(-12.75), Math.round(-12.75), Math.round(-12.5));
console.log(toSignedByte(-128), toSignedByte(127.9), toSignedByte(128));
