if (!Object.getOwnPropertyDescriptor(Symbol, "metadata")) {
    Object.defineProperty(Symbol, "metadata", { value: Symbol("declaration metadata") });
}

function route(path: string) {
    return (_value: Function, context: ClassDecoratorContext): void => {
        context.metadata!.route = path;
    };
}

@route("/readings")
class Station {
    reading(): number {
        return 21;
    }
}

console.log("메타데이터:", Station[Symbol.metadata]?.route);
console.log("메서드 값:", new Station().reading());
