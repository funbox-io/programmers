from math import gcd

def solution(numer1, denom1, numer2, denom2):
    # 1. 두 분수의 분모를 같게 만들기 (통분)
    denominator = denom1 * denom2
    num1 = numer1 * denom2
    num2 = numer2 * denom1

    # 2. 통분한 두 분자 더하기
    numerator = num1 + num2

    # 3. 분자와 분모를 최대공약수로 나누기 (약분)
    common = gcd(numerator, denominator)
    answer = [numerator // common, denominator // common]
    return answer