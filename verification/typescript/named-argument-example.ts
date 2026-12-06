function shippingLabel(options: {code: string; copies?: number; mode: string}) {
  var copies = options.copies === undefined ? 1 : options.copies;
  return options.code + ":" + copies + ":" + options.mode;
}

console.log(shippingLabel({mode: "긴급", code: "N3"}));
