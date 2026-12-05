function size(text: string | null): number {
  return text === null ? 0 : text.length;
}

console.log(size(null));
