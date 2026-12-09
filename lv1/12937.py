def solution(num):
    # 파이썬의 %는 음수에서도 0 또는 1을 돌려주므로 num이 음수여도 같은 식으로 판별된다(0은 짝수)
    # 시간 복잡도: O(1)
    return "Odd" if num % 2 else "Even"
