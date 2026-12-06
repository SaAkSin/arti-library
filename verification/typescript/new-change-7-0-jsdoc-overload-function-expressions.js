/**
 * @overload
 * @param {string} slot
 * @returns {string}
 *
 * @overload
 * @param {number} slot
 * @returns {number}
 *
 * @param {string | number} slot
 * @returns {string | number}
 */
const checkSlot = slot => slot;
/** @type {number} */
const selected = checkSlot(3);
