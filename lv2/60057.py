from itertools import groupby


def solution(s):
    # 자르는 단위를 1부터 len(s) // 2까지 모두 시도한다. 단위가 절반보다 길면 같은 조각이 두 번 나올 수 없어 압축되지 않으므로 볼 필요가 없다.
    # 단위마다 s를 조각으로 자르고, 연달아 같은 조각의 묶음마다 "반복 횟수(2 이상일 때만) + 조각"의 길이를 더한다. 끝에 남는 짧은 조각은 다른 조각과 같을 수 없어 그대로 더해진다.
    # 시간 복잡도: O(n^2) (n은 s의 길이, 단위 n / 2가지마다 O(n))
    answer = len(s)
    for unit in range(1, len(s) // 2 + 1):
        chunks = [s[start : start + unit] for start in range(0, len(s), unit)]
        length = 0
        for chunk, same_chunks in groupby(chunks):
            repeat = len(list(same_chunks))
            length += len(chunk) + (len(str(repeat)) if repeat > 1 else 0)
        answer = min(answer, length)
    return answer
