function reviseLabel(copies: number, label: {code: string}) {
  copies++;
  label.code = "수정";
  label = {code: "지역"};
  console.log(copies + ":" + label.code);
}

var copies = 2;
var label = {code: "원본"};
reviseLabel(copies, label);
console.log(copies + ":" + label.code);
