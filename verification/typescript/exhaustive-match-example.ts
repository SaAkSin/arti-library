type Light = "red" | "yellow" | "green";

function next(light: Light): Light {
  switch (light) {
    case "red":
      return "green";
    case "green":
      return "yellow";
    case "yellow":
      return "red";
    default: {
      const unreachable: never = light;
      return unreachable;
    }
  }
}

console.log(next(next(next("red"))));
