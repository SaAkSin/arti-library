class LockedShelf {
    #stock = 4;

    reading(): number {
        return this.#stock;
    }
}

var shelf = new LockedShelf();
console.log(shelf.reading(), Reflect.get(shelf, "#stock"));
