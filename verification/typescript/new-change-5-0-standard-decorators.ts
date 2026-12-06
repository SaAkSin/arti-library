function trace(method: (this: object) => string, context: ClassMethodDecoratorContext) {
    return function (this: object) {
        return String(context.name) + ":" + method.call(this);
    };
}
class Relay {
    @trace
    status() { return "준비"; }
}
console.log(new Relay().status());
