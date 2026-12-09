def solution(n):
    # 연속한 자연수로 n을 나타내는 방법의 수는 n의 홀수 약수의 개수와 같다. 홀수 약수 d마다, 길이 d인 표현(가운데 수 n / d)과 길이 2n / d인 표현 가운데 첫 수가 양수인 쪽이 정확히 하나씩 대응된다.
    # 시간 복잡도: O(sqrt(n))
    while n % 2 == 0:
        n //= 2  # 홀수 약수는 2를 모두 떼어 낸 홀수 부분의 약수와 같다
    count = 0
    divisor = 1
    while divisor * divisor <= n:
        if n % divisor == 0:
            count += 1 if divisor * divisor == n else 2
        divisor += 2
    return count
