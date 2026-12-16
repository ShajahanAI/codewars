// https://www.codewars.com/kata/56f4ff45af5b1f8cd100067d/train/javascript

// Passed

function sortByName(ary) {
  let numberToStringMap = {
    0: "zero",
    1: "one",
    2: "two",
    3: "three",
    4: "four",
    5: "five",
    6: "six",
    7: "seven",
    8: "eight",
    9: "nine",
    10: "ten",
    11: "eleven",
    12: "twelve",
    13: "thirteen",
    14: "fourteen",
    15: "fifteen",
    16: "sixteen",
    17: "seventeen",
    18: "eighteen",
    19: "nineteen",
    20: "twenty",
    30: "thirty",
    40: "forty",
    50: "fifty",
    60: "sixty",
    70: "seventy",
    80: "eighty",
    90: "ninety",
  };

  for (let num = 100; num < 1000; num += 100) {
    numberToStringMap[num] = numberToStringMap[num / 100] + " hundred";
  }

  let stringToNumberMap = {};
  Object.keys(numberToStringMap).map((number) => {
    let numString = numberToStringMap[number];
    stringToNumberMap[numString] = number;
  });

  function numToString(number) {
    // converts num from 0 - 999 to their string version;
    let partsArray = [];
    let digits = String(number).split("").map(Number);
    if (number in numberToStringMap) {
      return numberToStringMap[number];
    }

    let breakEarly = false;
    for (let idx = 0; idx < digits.length; idx++) {
      let digit = Number(digits[idx]);
      if (digit === 0) {
        continue;
      }

      let num;
      if (idx === 1 && digits.length === 3 && digit === 1) {
        // could be ten, eleven, twelve, etc
        num = 10 + digits[2];
        breakEarly = true;
      } else {
        num = digit * 10 ** (digits.length - idx - 1);
      }
      let part = numberToStringMap[num];
      partsArray.push(part);

      if (breakEarly) {
        break;
      }
    }

    let numString = partsArray.join(" ");
    numberToStringMap[number] = numString;
    stringToNumberMap[numString] = String(number);

    return numString;
  }

  let result = ary
    .map(numToString)
    .sort()
    .map((numString) => {
      return Number(stringToNumberMap[numString]);
    });
  return result;
}

const output = sortByName([9, 99, 999]);
console.log(output);