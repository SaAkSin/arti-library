type SlotResult = { status: "ok"; remaining: number } | { status: "failed"; reason: string };

function remainingSlots(reserved: number): SlotResult {
  if (reserved > 4) {
    return { status: "failed", reason: "예약 상한 초과" };
  }
  return { status: "ok", remaining: 4 - reserved };
}

for (var reserved = 4; reserved <= 5; reserved += 1) {
  var result = remainingSlots(reserved);
  console.log(result.status === "ok" ? result.remaining : result.reason);
}
