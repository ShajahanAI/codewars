// https://www.codewars.com/kata/58177df1e7f457b89d000327/train/javascript

// Passed

function calculateRetirement(deposit, targetBalance) {
  let result = new Object();
  let interestRates = [1, 2, 3, 4, 5, 6];
  for (const interestRate of interestRates) {
    let currentVal = 0;
    let yearsRequired = 0;
    while (currentVal < targetBalance) {
      currentVal += deposit;
      currentVal += currentVal * (interestRate / 100);
      yearsRequired++;
    }

    result[interestRate] = yearsRequired;
  }

  return result;
}

const output = calculateRetirement(100, 10000);
console.log(output);