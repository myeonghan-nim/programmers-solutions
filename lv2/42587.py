from collections import deque


def solution(priorities, location):
    # 규칙대로 큐를 돌리되, 우선순위가 같은 프로세스를 구별하려고 큐에는 (처음 위치, 우선순위)를 함께 넣는다.
    # '더 높은 프로세스가 남아 있는가'는 남은 우선순위를 오름차순으로 정렬해 둔 리스트의 맨 끝(최댓값)과 비교해 알아내고, 실행할 때마다 그 끝을 떼어 낸다.
    # 시간 복잡도: O(N log N + N * P) (N은 프로세스 수, P는 우선순위 종류 수. 큐가 한 바퀴 돌 때마다 현재 최댓값인 프로세스가 모두 실행되므로 P바퀴 안에 끝난다)
    queue = deque(enumerate(priorities))
    remaining = sorted(priorities)
    executed = 0
    while True:
        index, priority = queue.popleft()
        if priority < remaining[-1]:
            queue.append((index, priority))
            continue
        remaining.pop()
        executed += 1
        if index == location:
            return executed
