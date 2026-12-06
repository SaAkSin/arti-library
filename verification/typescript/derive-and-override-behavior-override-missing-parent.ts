class Shelf {
    label(): string {
        return "공통";
    }
}

class OpenShelf extends Shelf {
    override lable(): string {
        return "오타";
    }
}
