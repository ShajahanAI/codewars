# https://www.codewars.com/kata/57bf599f102a39bb1e000ae5/train/python

# Passed

def fibs_fizz_buzz(n):
    memo = dict()
    def get_fibo_number(pos):
        if pos == 0 or pos == 1:
            return 1
        elif pos in memo:
            return memo[pos]
        
        fibo_num = get_fibo_number(pos - 2) + get_fibo_number(pos - 1) 
        memo[pos] = fibo_num
        
        return fibo_num
    
    result = []
    for pos in range(n):
        fibo_num = get_fibo_number(pos)
        if fibo_num % 15 == 0:
            result.append('FizzBuzz')
        elif fibo_num % 3 == 0:
            result.append('Fizz')
        elif fibo_num % 5 == 0:
            result.append('Buzz')
        else:
            result.append(fibo_num)

    return result

output = fibs_fizz_buzz(20)
print(output)