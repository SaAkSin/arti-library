type Shape =
  | { kind: "circle"; radius: number }
  | { kind: "rect"; width: number; height: number };

function radiusOf(shape: Shape): number {
  return shape.radius;
}

console.log(radiusOf({ kind: "circle", radius: 1 }));
