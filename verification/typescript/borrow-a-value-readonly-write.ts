function change(view: Readonly<{ count: number }>): void {
    view.count = 23;
}

change({ count: 21 });
