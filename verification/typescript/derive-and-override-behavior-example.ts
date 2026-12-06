class Label {
    heading(): string {
        return "수납";
    }

    caption(): string {
        return "일반";
    }
}

class PriorityLabel extends Label {
    override caption(): string {
        return super.caption() + " / 우선";
    }
}

var label = new PriorityLabel();
console.log(label.heading(), label.caption());
