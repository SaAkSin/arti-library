export function selected(reports: { code: string }[] | { code: number }[]) { return reports.filter(row => Boolean(row.code)); }
