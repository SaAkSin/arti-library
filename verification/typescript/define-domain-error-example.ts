class MissingShippingLabel extends Error {
  shipment: string;

  constructor(shipment: string) {
    super("배송표 없음");
    this.shipment = shipment;
  }
}

const issue = new MissingShippingLabel("S-42");
try {
  throw issue;
} catch (problem) {
  if (problem instanceof MissingShippingLabel) {
    console.log(problem.message, problem.shipment);
  } else {
    throw problem;
  }
}
