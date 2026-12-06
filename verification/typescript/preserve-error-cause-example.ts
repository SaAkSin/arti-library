const original = new Error("장치 기록 없음");
function loadBatch(): never {
  try {
    throw original;
  } catch (cause) {
    if (!(cause instanceof Error)) {
      throw cause;
    }
    throw new Error("묶음 읽기 실패", { cause });
  }
}

try {
  loadBatch();
} catch (wrapped) {
  if (wrapped instanceof Error && wrapped.cause instanceof Error) {
    console.log(wrapped.message);
    console.log(wrapped.cause.message);
    console.log(wrapped.cause === original);
  } else {
    throw wrapped;
  }
}
