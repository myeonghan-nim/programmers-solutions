from functools import reduce
from itertools import permutations
from operator import add, mul, sub


def solution(expression):
    # 우선순위 6가지를 모두 시도한다. 우선순위가 가장 낮은 연산자가 가장 나중에 계산되므로, 그 연산자로 수식을 쪼개 조각마다 남은 연산자로 먼저 값을 구한 뒤 왼쪽부터 차례로 계산한다.
    # 시간 복잡도: O(len(expression)) (우선순위 6가지마다 수식을 최대 3단계로 쪼갠다)
    operations = {"+": add, "-": sub, "*": mul}

    def evaluate(part, low_to_high):
        if not low_to_high:
            return int(part)
        lowest, *rest = low_to_high
        values = [evaluate(piece, rest) for piece in part.split(lowest)]
        return reduce(operations[lowest], values)

    return max(abs(evaluate(expression, order)) for order in permutations(operations))
