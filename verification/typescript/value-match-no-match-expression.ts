const code = 200;
const label = match (code) {
  200 => "ok",
  _ => "other",
};
console.log(label);
