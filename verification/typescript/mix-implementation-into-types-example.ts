type CodeSource = new (...inputs: any[]) => { code(): string };

function withTag<T extends CodeSource>(Base: T) {
    return class extends Base {
        tag(): string {
            return "[" + this.code() + "]";
        }

        fileLabel(): string {
            return "보관 " + this.tag();
        }
    };
}

class Desk {
    code(): string {
        return "D4";
    }
}

class Locker {
    code(): string {
        return "L7";
    }
}

var TaggedDesk = withTag(Desk);
var TaggedLocker = withTag(Locker);
console.log(new TaggedDesk().fileLabel(), new TaggedLocker().fileLabel());
