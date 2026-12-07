function record<This, Args extends unknown[], Result>(
    original: (this: This, ...args: Args) => Result,
    context: ClassMethodDecoratorContext<This, (this: This, ...args: Args) => Result>,
) {
    return function (this: This, ...args: Args): Result {
        console.log("기록 시작:", String(context.name));
        try {
            return original.apply(this, args);
        } finally {
            console.log("기록 종료");
        }
    };
}

class Station {
    @record
    sample(quantity: number): number {
        return quantity * 2;
    }
}

const result = new Station().sample(21);
console.log("감싼 결과:", result);
