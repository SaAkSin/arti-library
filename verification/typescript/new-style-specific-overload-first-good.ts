declare function locate(value: { label: string }): number;
declare function locate(value: object): number | string;
const slot: number = locate({ label: "front" });
