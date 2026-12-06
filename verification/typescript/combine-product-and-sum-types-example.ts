interface Pickup {
    kind: "pickup";
    branch: string;
    locker: number;
}

interface Delivery {
    kind: "delivery";
    street: string;
    floor: number;
}

type Route = Pickup | Delivery;

function destination(route: Route): string {
    switch (route.kind) {
        case "pickup":
            return route.branch + "/" + route.locker;
        case "delivery":
            return route.street + "/" + route.floor;
    }
}

console.log(
    destination({ kind: "pickup", branch: "서관", locker: 7 }),
    destination({ kind: "delivery", street: "북로", floor: 2 }),
);
