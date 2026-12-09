def solution(n, numlist):
    # 배수는 n으로 나눈 나머지가 0인 수이고, 앞에서부터 고르면 원래 순서가 그대로 유지된다
    # 시간 복잡도: O(m), m은 numlist의 길이
    return [number for number in numlist if number % n == 0]
