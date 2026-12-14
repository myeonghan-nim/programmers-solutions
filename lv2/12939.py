def solution(s):
    # 공백으로 나눈 숫자들을 하나씩 보면서 가장 작은 값과 가장 큰 값을 갱신한다.
    # 시간 복잡도: O(n)
    numbers = list(map(int, s.split()))
    return f"{min(numbers)} {max(numbers)}"
