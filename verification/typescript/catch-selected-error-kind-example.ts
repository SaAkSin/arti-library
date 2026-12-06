function dispatch(problem: unknown): void {
  try {
    throw problem;
  } catch (caught: unknown) {
    if (caught instanceof RangeError) {
      console.log("입력 수정:", caught.message);
    } else {
      throw caught;
    }
  }
}

dispatch(new RangeError("범위 초과"));
const unexpected = "연결 응답 없음";
try {
  dispatch(unexpected);
} catch (caught: unknown) {
  console.log("바깥 처리:", caught === unexpected);
}
