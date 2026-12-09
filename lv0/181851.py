import heapq


def solution(rank, attendance):
    # 참석 가능한 학생 번호 중 등수가 가장 좋은 3명(a, b, c)만 뽑아 10000×a + 100×b + c로 합친다
    # 시간 복잡도: O(n), n은 rank의 길이
    a, b, c = heapq.nsmallest(3, (i for i in range(len(rank)) if attendance[i]), key=lambda i: rank[i])
    return 10000 * a + 100 * b + c
