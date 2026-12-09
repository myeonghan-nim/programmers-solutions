from collections import Counter


def solution(a):
    # 교집합에 들어갈 공통 원소 v를 정하면, 앞에서부터 v를 포함하고 서로 다른 인접 두 원소를 탐욕적으로 짝지은 수가 최대다. 짝의 수는 v의 등장 횟수를 넘지 못하므로 많이 나온 v부터 보고 더 나아질 수 없으면 멈춘다.
    # 시간 복잡도: O(n * k), k는 실제로 검사하는 후보 수
    answer = 0
    for v, count in Counter(a).most_common():
        if count * 2 <= answer:
            break
        pairs = 0
        i = 0
        while i < len(a) - 1:
            if (a[i] == v or a[i + 1] == v) and a[i] != a[i + 1]:
                pairs += 1
                i += 2
            else:
                i += 1
        answer = max(answer, pairs * 2)
    return answer
