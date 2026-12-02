def solution(data, col, row_begin, row_end):
    # 오름차순과 내림차순이 섞인 정렬은 내림차순으로 볼 값의 부호를 뒤집어 (col번째 값, -기본키) 튜플 하나를 키로 쓰면 한 번에 끝난다. 그 뒤에는 문제에 적힌 대로 S_i를 구해 XOR로 누적한다.
    # 시간 복잡도: O(n log n + nm) (n은 행의 수, m은 컬럼의 수)
    rows = sorted(data, key=lambda row: (row[col - 1], -row[0]))

    answer = 0
    for i in range(row_begin, row_end + 1):
        answer ^= sum(value % i for value in rows[i - 1])  # 문제의 행과 컬럼 번호는 1부터, 리스트 인덱스는 0부터 센다
    return answer
