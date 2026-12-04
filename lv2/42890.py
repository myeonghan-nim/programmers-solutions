from itertools import combinations


def solution(relation):
    # 열의 조합을 크기가 작은 것부터 모두 살펴보며, 그 열들만 뽑았을 때 모든 행이 서로 다르면(유일성) 후보 키로 등록한다.
    # 최소성은 '이미 찾은 후보 키를 통째로 포함하는 조합은 건너뛰기'로 지킨다. 작은 조합부터 보기 때문에, 유일성이 깨지지 않게 열을 뺄 수 있는 조합이라면 그 속의 후보 키가 반드시 먼저 등록돼 있다.
    # 시간 복잡도: O(2^C * (R * C + K)) (C는 열 수, R은 행 수, K는 후보 키 수)
    column_count = len(relation[0])
    candidate_keys = []
    for size in range(1, column_count + 1):
        for columns in combinations(range(column_count), size):
            if any(key.issubset(columns) for key in candidate_keys):
                continue
            projected = {tuple(row[column] for column in columns) for row in relation}
            if len(projected) == len(relation):
                candidate_keys.append(set(columns))
    return len(candidate_keys)
