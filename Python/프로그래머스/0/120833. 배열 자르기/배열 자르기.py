def solution(numbers, num1, num2):
    answer = []
    data = 0
    
    for num in range(len(numbers)):
        
        if num1 <= num <=num2:
            answer.append(numbers[num])
            print(answer)
    
    return answer