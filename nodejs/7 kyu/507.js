// https://www.codewars.com/kata/540de1f0716ab384b4000828/train/javascript

// Passed

function spread(func, args) {
  let result = func(...args);
  return result;
}

const output = spread(
  function (x, y) {
    return x + y;
  },
  [1, 2],
);
console.log(output);