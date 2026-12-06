declare function transport(path: string): boolean;
declare function transport(path: string, retries: number): boolean;
transport("/rooms", undefined);
