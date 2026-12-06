type Delivery = { depot?: { code: string } | null };

function depotCode(delivery: Delivery | null | undefined) {
  return delivery?.depot?.code;
}

console.log(depotCode(null), depotCode({ depot: null }), depotCode({ depot: { code: "N3" } }));
