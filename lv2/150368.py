from itertools import product


def solution(users, emoticons):
    # 할인율이 4가지뿐이고 이모티콘이 최대 7개라 할인율 조합은 4^7 = 16384가지밖에 안 되므로 전부 시도한다. 결과를 (가입자 수, 판매액) 튜플로 두면 튜플은 앞 원소부터 비교하므로 max가 문제의 우선순위(가입자 먼저, 판매액 다음)를 그대로 따른다
    # 시간 복잡도: O(4^m * n * m), n은 사용자 수, m은 이모티콘 수
    best = (0, 0)
    for rates in product((10, 20, 30, 40), repeat=len(emoticons)):
        subscribers = sales = 0
        for min_rate, budget in users:
            # 정가가 100의 배수라 할인가는 항상 정수로 떨어진다
            cost = sum(price * (100 - rate) // 100 for price, rate in zip(emoticons, rates) if rate >= min_rate)
            if cost >= budget:
                subscribers += 1
            else:
                sales += cost
        best = max(best, (subscribers, sales))
    return list(best)
