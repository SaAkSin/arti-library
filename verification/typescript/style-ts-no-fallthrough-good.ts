function label(code: number): string {
  let text = "other";
  switch (code) {
    case 200:
      text = "ok";
      break;
    case 404:
      text = "missing";
      break;
  }
  return text;
}

console.log(label(200));
