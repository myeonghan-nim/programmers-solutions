from math import factorial


def solution(n, k):
    # 맨 앞 사람을 정하면 나머지를 세우는 방법은 (남은 사람 수 - 1)!가지다. 그래서 순서를 그 수로 나눈 몫은 남은 사람 가운데 몇 번째가 맨 앞에 서는지를, 나머지는 그 묶음 안에서의 순서를 알려 준다.
    # 시간 복잡도: O(n^2)
    people = list(range(1, n + 1))
    k -= 1  # 몫과 나머지를 바로 쓸 수 있게 0부터 세는 순서로 바꾼다.
    line = []
    for rest in range(n - 1, -1, -1):
        index, k = divmod(k, factorial(rest))
        line.append(people.pop(index))
    return line
