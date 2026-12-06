function dispatch(observer: (label: string, index?: number) => void) { observer("서가", 2); }
dispatch((label, index) => console.log(label, index.toFixed()));
