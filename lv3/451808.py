from collections import Counter
from itertools import permutations


def solution(n, submit):
    # 가능한 비밀번호 3024개를 후보로 두고, 단서를 받을 때마다 그 단서가 나올 수 없는 후보를 지운다. 다음에 제출할 수는 남은 후보 가운데, 어떤 단서가 돌아오든 남게 될 후보 수의 최댓값이 가장 작은 것으로 고른다.
    # 3024개 비밀번호를 모두 돌려 보면 제출이 6번을 넘지 않는다. 제출마다 비밀번호가 바뀌어도 마지막 비밀번호는 그동안의 단서와 모두 맞으므로, 처음부터 그 비밀번호였던 경우와 같다.
    # 시간 복잡도: O(c^2) (c는 남은 후보 수이고, 첫 제출을 고정했으므로 840 이하)
    def clue(guess, secret):
        strikes = sum(a == b for a, b in zip(guess, secret))
        return strikes, len(set(guess) & set(secret)) - strikes

    candidates = ["".join(digits) for digits in permutations("123456789", 4)]
    # 첫 제출은 어느 후보를 골라도 숫자와 자리만 바꾼 같은 상황이라 계산 없이 고정한다. 그대로 계산하면 3024 * 3024번을 비교해야 한다.
    guess = "1234"
    while len(candidates) > 1:
        response = submit(int(guess))
        answer = int(response[0]), int(response[3])
        candidates = [secret for secret in candidates if clue(guess, secret) == answer]
        guess = min(candidates, key=lambda option: max(Counter(clue(option, secret) for secret in candidates).values()))
    return int(candidates[0])
