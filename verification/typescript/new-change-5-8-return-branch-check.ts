declare const draft: any;
export function accepted(open: boolean): number { return open ? draft : "보류"; }
