// https://www.codewars.com/kata/6afbc38d33f5e4675bb7d3ca/train/javascript

// Passed

function bobasDrunk(width, bobas) {
  let result = 0;
  for (const bobaWidth of bobas) {
    if (bobaWidth <= width) {
      result++;
    } else {
      break;
    }

    width--;
  }

  return result;
}

const output = bobasDrunk(5, [2, 2, 4, 1]);
console.log(output);