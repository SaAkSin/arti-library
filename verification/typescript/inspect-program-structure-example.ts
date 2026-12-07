interface Reading {
    count: number;
}

class Station {
    sample(): Reading {
        return { count: 21 };
    }
}

const members = Object.getOwnPropertyNames(Station.prototype).sort();
console.log("클래스:", Station.name);
console.log("프로토타입:", members.join(" "));
console.log("값의 종류:", typeof new Station().sample().count);
