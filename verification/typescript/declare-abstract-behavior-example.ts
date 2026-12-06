abstract class Shipment {
    protected abstract destination(): string;

    label(): string {
        return "행선지: " + this.destination();
    }
}

class PickupShipment extends Shipment {
    protected destination(): string {
        return "서쪽 창고";
    }
}

console.log(new PickupShipment().label());
