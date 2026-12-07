function normalize(code: string): string {
  return code.toUpperCase();
}

export function label(code: string): string {
  return "배송표 " + normalize(code);
}
