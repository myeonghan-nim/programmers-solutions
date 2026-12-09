def solution(num, n):
    # num을 n으로 나눈 나머지가 0이면 배수이므로 1, 아니면 0을 돌려준다
    # 시간 복잡도: O(1)
    return int(num % n == 0)
