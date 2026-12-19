// https://www.codewars.com/kata/5d7c7697e8ad48001e642964/train/javascript

// Passed

function cubeTimes(times) {
  let sortedTimes = times.sort((a, b) => a - b);
  let validTimes = sortedTimes.slice(1, 4);
  let averageTime =
    Math.round((validTimes.reduce((prev, curr) => prev + curr, 0) / 3) * 100) /
    100;
  let fastestTime = sortedTimes[0];

  let result = [averageTime, fastestTime];
  return result;
}

const output = cubeTimes([9.5, 7.6, 11.4, 10.5, 8.1]);
console.log(output);