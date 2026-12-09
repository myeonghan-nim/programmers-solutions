def solution(emergency):
    # 내림차순으로 정렬한 리스트에서 각 응급도가 몇 번째(1부터)에 있는지가 진료 순서다. 응급도는 서로 달라서 값을 키로 순위를 미리 담아 둘 수 있다
    # 시간 복잡도: O(n log n), n은 emergency의 길이
    rank = {e: i for i, e in enumerate(sorted(emergency, reverse=True), 1)}
    return [rank[e] for e in emergency]
