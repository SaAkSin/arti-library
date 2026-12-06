try {
  throw "연결 응답 없음";
} catch (caught: unknown) {
  console.log(caught.message);
}
