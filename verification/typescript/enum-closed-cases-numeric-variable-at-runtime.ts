enum QueueSlot {
    First = 0,
    Second = 1,
}

function passSlot(value: number): QueueSlot {
    return value;
}

var unchecked = passSlot(90);
console.log(unchecked, QueueSlot[unchecked]);
