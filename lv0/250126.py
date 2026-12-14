def solution(storage, num):
    # 같은 물건의 개수를 딕셔너리에 모아 더한 뒤, 개수가 가장 많은 물건의 이름을 찾는다
    # 시간 복잡도: O(n), n은 storage의 길이
    counts = {}
    for name, count in zip(storage, num):
        counts[name] = counts.get(name, 0) + count
    return max(counts, key=lambda x: counts[x])
