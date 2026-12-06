function readManifest(available: boolean): string {
  if (!available) {
    throw new Error("목록 없음");
  }
  return "읽기 완료";
}

for (var index = 0; index < 2; index += 1) {
  try {
    console.log(readManifest(index === 0));
  } catch (problem) {
    if (problem instanceof Error) {
      console.log("처리:", problem.message);
    } else {
      throw problem;
    }
  }
}
