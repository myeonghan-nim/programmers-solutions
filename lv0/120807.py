def solution(num1, num2):
    # 참/거짓이 아니라 1과 -1을 돌려줘야 하므로 비교 결과를 조건식으로 바꾼다
    # 시간 복잡도: O(1)
    return 1 if num1 == num2 else -1
