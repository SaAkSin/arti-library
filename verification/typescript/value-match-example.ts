type Code = 200 | 201 | 404;

function label(code: Code): string {
  switch (code) {
    case 200:
    case 201:
      return "ok";
    case 404:
      return "missing";
    default: {
      const unhandled: never = code;
      throw new Error(`처리하지 않은 코드: ${unhandled}`);
    }
  }
}

console.log([200, 201, 404].map((c) => label(c as Code)).join(","));
