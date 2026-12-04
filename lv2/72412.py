from bisect import bisect_left
from collections import defaultdict
from itertools import product


def solution(info, query):
    # 문의는 항목마다 값 하나 아니면 "-"(상관없음)이므로, 지원자 한 명이 해당될 수 있는 문의 조건은 2^4 = 16가지뿐이다.
    # 지원자의 점수를 그 16가지 조건에 미리 다 넣고 정렬해 두면, 문의마다 그 조건의 점수 목록에서 이분 탐색으로 X점 이상인 사람 수를 바로 센다.
    # 시간 복잡도: O(N log N + Q log N) (N은 지원자 수, Q는 문의 수)
    scores_by_condition = defaultdict(list)
    for applicant in info:
        *fields, score = applicant.split()
        for condition in product(*((field, "-") for field in fields)):
            scores_by_condition[condition].append(int(score))
    for scores in scores_by_condition.values():
        scores.sort()

    answer = []
    for question in query:
        *fields, score = question.replace(" and ", " ").split()
        scores = scores_by_condition.get(tuple(fields), [])
        answer.append(len(scores) - bisect_left(scores, int(score)))
    return answer
