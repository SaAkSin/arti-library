declare const require: { main: unknown };
declare const module: unknown;

console.log("모듈 초기화");
if (require.main === module) {
  console.log("직접 실행");
}

export function title(): string {
  return "배송표";
}
