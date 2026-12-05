def solution(expressions):
    # 2진법부터 9진법까지를 후보로 두고, 수식에 쓰인 가장 큰 숫자를 표현할 수 없는 진법과 결괏값이 남아 있는 수식이 성립하지 않는 진법을 지운다. 지워진 결괏값은 남은 후보 진법 모두에서 같게 나올 때만 채운다.
    # 시간 복잡도: O(n) (n은 수식의 수, 진법 후보와 자릿수는 상수)
    def calculate(left, operator, right, base):
        left, right = int(left, base), int(right, base)
        return left + right if operator == "+" else left - right

    def to_base(number, base):
        digits = ""
        while number:
            number, digit = divmod(number, base)
            digits = str(digit) + digits
        return digits or "0"

    parsed = [expression.split() for expression in expressions]
    max_digit = max(char for char in "".join(expressions) if char.isdigit())
    bases = [
        base
        for base in range(max(int(max_digit) + 1, 2), 10)
        if all(result == "X" or calculate(left, operator, right, base) == int(result, base) for left, operator, right, _, result in parsed)
    ]

    answer = []
    for left, operator, right, _, result in parsed:
        if result == "X":
            results = {to_base(calculate(left, operator, right, base), base) for base in bases}
            answer.append(f"{left} {operator} {right} = {results.pop() if len(results) == 1 else '?'}")
    return answer
