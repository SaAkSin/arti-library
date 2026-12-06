/** @param {{ seat: number } | null} value
 * @returns {asserts value is { seat: number }}
 */
const ensureSeat = value => {
    if (value === null) throw new Error("자리를 확인하세요");
};
/** @param {{ seat: number } | null} value */
function showSeat(value) {
    ensureSeat(value);
    return value.seat;
}
