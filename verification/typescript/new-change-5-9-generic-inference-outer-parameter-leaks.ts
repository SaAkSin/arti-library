declare function process<Input, Output>(handler: { use: (input: Input) => Output }, input: Input): Output;
declare function wrap<Handler>(use: Handler): { use: Handler };
declare function identity<Value>(value: Value): Value;
export const response: number = process(wrap(identity), 14);
