// https://www.codewars.com/kata/5b5097324a317afc740000fe/train/javascript

// Passed

function binaryCleaner(arr) {
  let numbersLessThanTwo = [];
  let indicesOfNumbersGreaterThanOne = [];
  for (let idx = 0; idx < arr.length; idx++) {
    let num = arr[idx];
    if (num < 2) {
      numbersLessThanTwo.push(num);
    } else {
      indicesOfNumbersGreaterThanOne.push(idx);
    }
  }

  let result = [numbersLessThanTwo, indicesOfNumbersGreaterThanOne];
  return result;
}

const output = binaryCleaner([
  0, 1, 2, 1, 0, 2, 1, 1, 1, 0, 4, 5, 6, 2, 1, 1, 0,
]);
console.log(output);