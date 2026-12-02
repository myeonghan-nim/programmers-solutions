def solution(a, b):
    # 내적은 같은 위치끼리 곱한 값의 합이고, 두 배열의 길이가 같으므로 zip으로 짝지으면 남는 원소가 없다
    # 시간 복잡도: O(n)
    return sum(x * y for x, y in zip(a, b))
