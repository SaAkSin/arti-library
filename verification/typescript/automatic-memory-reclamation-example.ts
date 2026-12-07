function observeBindings(): void {
    let original: { label: string } | null = { label: "측정 자료" };
    let alias: { label: string } | null = original;

    original = null;
    console.log("남은 이름:", alias.label);
    alias = null;
    console.log("직접 참조 제거:", original === null && alias === null);
}

observeBindings();
