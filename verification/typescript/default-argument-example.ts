function addMark(marks: number[] = []) {
  marks.push(1);
  return marks.length;
}

var kept: number[] = [];
console.log(addMark(), addMark(), addMark(undefined), addMark(kept), addMark(kept));
