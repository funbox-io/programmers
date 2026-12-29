def solution(n):
    answer = 0  # 합계를 0에서 시작

    # 1부터 n까지 하나씩 확인
    for number in range(1, n + 1):
        # 2로 나눈 나머지가 0이면 짝수
        if number % 2 == 0:
            answer = answer + number

    return answer  # 모든 짝수를 더한 결과