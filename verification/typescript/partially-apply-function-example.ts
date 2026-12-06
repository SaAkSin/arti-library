function badgeLine(prefix: string, name: string, ending: string): string {
    return prefix + name + ending;
}

var book = (name: string, ending: string) => badgeLine("책: ", name, ending);
console.log(book("지도", "."), book("수첩", "!"));
