function makeParcel() {
  return {weight: 3};
}

const parcel = makeParcel();
parcel.weight += 2;
parcel = makeParcel();
