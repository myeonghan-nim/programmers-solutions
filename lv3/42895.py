def solution(n, number):
    # n을 k번 써서 만들 수 있는 수의 집합을, i번과 k-i번으로 만든 집합끼리 사칙연산해 k = 1부터 8까지 차례로 쌓는다. number가 처음 나타나는 k가 답이다.
    # 시간 복잡도: O(8 * |S|^2), |S|는 한 단계에서 만들어지는 수의 개수
    made = [set() for _ in range(9)]
    for k in range(1, 9):
        made[k].add(int(str(n) * k))
        for i in range(1, k):
            for a in made[i]:
                for b in made[k - i]:
                    made[k].update((a + b, a - b, a * b))
                    if b:
                        made[k].add(a // b)
        if number in made[k]:
            return k
    return -1
