class Listing { total = 7; }
/** @param {Listing | undefined} row */
function read(row) {
    if (/** @type {any} */ (row).undocumented) return row.total;
}
