def solution(arr, k):
    # 곱할지 더할지는 원소가 아니라 k의 홀짝으로 정해지므로 모든 원소에 같은 연산이 적용된다
    return [x * k if k % 2 else x + k for x in arr]
