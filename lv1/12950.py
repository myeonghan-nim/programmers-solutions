def solution(arr1, arr2):
    # 두 행렬의 행과 열 크기가 같으므로 zip으로 행끼리, 다시 열끼리 짝지으면 인덱스 없이 같은 자리의 값을 만난다
    # 시간 복잡도: O(행 수 * 열 수)
    return [[a + b for a, b in zip(row1, row2)] for row1, row2 in zip(arr1, arr2)]
