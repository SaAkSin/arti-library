type SlotResult = { status: "ok"; remaining: number } | { status: "failed"; reason: string };
function showRemaining(result: SlotResult): number {
  return result.remaining;
}
