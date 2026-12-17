// https://www.codewars.com/kata/5bf774a81505a7413400006a/train/javascript

// Passed

function fix(paragraph) {
  let capitalizeWord = (word) => word[0].toUpperCase() + word.slice(1);
  let transformSentence = (sentence) => {
    if (sentence.length === 0) {
      return sentence;
    }

    let words = sentence.trim().split(" ");
    words[0] = capitalizeWord(words[0]);

    let transformedSentence = words.join(" ");
    return transformedSentence;
  };

  let sentences = paragraph.split(".");
  let result = sentences.map(transformSentence).join(". ").trim();
  return result;
}

const output = fix("hi.");
console.log(output);