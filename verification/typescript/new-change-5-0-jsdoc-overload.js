/** @overload @param {string} token @returns {string} */
/** @overload @param {number} token @returns {number} */
/** @param {string | number} token */
function keepToken(token) { return token; }
/** @type {number} */
const seat = keepToken(8);
