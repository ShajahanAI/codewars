// https://www.codewars.com/kata/5a08a64b7bbb9e237f000a0d/train/javascript

// Passed

function kira(a, b, c) {
  let maxRemainder = 0;
  for (let idx = 0; idx < Math.min(a.length, b.length); idx++) {
    maxRemainder = Math.max(maxRemainder, a[idx] % b[idx]);
  }

  let result = maxRemainder % 2 === 0 ? c.toLowerCase() : c.toUpperCase();
  return result;
}

const output = kira([16, 16], [10, 5], "Doctor");
console.log(output);