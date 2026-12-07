function readBatch(readFails: boolean, cleanupFails: boolean): string {
  var handle = { open: true };
  try {
    if (readFails) {
      throw new Error("읽기 실패");
    }
    return "읽기 완료";
  } finally {
    handle.open = false;
    console.log("열려 있음:", handle.open);
    if (cleanupFails) {
      throw new Error("정리 실패");
    }
  }
}

var inputs = [[false, false], [true, false], [true, true]];
for (var index = 0; index < inputs.length; index += 1) {
  try {
    console.log(readBatch(inputs[index][0], inputs[index][1]));
  } catch (problem) {
    if (problem instanceof Error) {
      console.log(problem.message, "cause" in problem);
    } else {
      throw problem;
    }
  }
}
