class Workbench { decorate(...args: unknown[]) {} }
class Station extends Workbench {
    build() {
        class Panel {
            @super.decorate
            reset() {}
        }
        return Panel;
    }
}
