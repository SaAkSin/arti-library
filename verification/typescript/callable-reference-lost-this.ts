class Greeter {
  constructor(private prefix: string) {}

  hello(name: string): string {
    return `${this.prefix} ${name}`;
  }
}

const greeter = new Greeter("안녕");
console.log(["a"].map((name) => greeter.hello(name)).join(","));
console.log(["a"].map(greeter.hello).join(","));
