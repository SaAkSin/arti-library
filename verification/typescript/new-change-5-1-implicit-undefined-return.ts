function clearNotice(): undefined {}
function schedule(callback: () => undefined) { return callback; }
const later = schedule(() => {});
