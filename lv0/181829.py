def solution(board, k):
    # 조건이 값이 아니라 인덱스에 걸려 있으므로 enumerate로 값과 함께 행 번호, 열 번호를 꺼낸다
    # 시간 복잡도: O(n * m), n과 m은 board의 행 수와 열 수
    return sum(value for i, row in enumerate(board) for j, value in enumerate(row) if i + j <= k)
