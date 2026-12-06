Object.defineProperty(Symbol, "metadata", { value: Symbol("meta") });
function track(_: Function, context: ClassDecoratorContext) {
    context.metadata!.catalog = "자동";
}
@track
class Listing {}
console.log(Listing[Symbol.metadata]!.catalog);
