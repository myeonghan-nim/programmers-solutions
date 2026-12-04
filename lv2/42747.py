def solution(citations):
    # 인용 횟수를 내림차순으로 정렬하면, rank번째(1부터) 논문이 rank번 이상 인용됐다는 것은 곧 'rank번 이상 인용된 논문이 rank편 이상'이라는 뜻이다.
    # 뒤로 갈수록 인용 횟수는 줄고 rank는 커지므로 이 조건은 앞에서부터 이어지다가 한 번 깨지면 다시 성립하지 않는다. 그래서 조건을 만족하는 논문 수가 그대로 가장 큰 h다.
    # 시간 복잡도: O(N log N)
    ranked = sorted(citations, reverse=True)
    return sum(1 for rank, count in enumerate(ranked, 1) if count >= rank)
