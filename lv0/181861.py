def solution(arr):
    # 반복 횟수가 원소 값과 같으므로 안쪽 반복을 a번 돌려 a를 a개 담는다
    return [a for a in arr for _ in range(a)]
