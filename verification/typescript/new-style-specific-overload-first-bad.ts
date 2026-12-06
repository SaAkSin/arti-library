declare function locate(value: object): number | string;
declare function locate(value: { label: string }): number;
const slot: number = locate({ label: "front" });
