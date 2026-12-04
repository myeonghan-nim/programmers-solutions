def solution(s):
    # 회전한 문자열마다 스택으로 올바른 괄호 문자열인지 검사한다. 여는 괄호는 쌓고, 닫는 괄호는 스택 맨 위의 여는 괄호와 짝이 맞을 때만 꺼내며, 끝났을 때 스택이 비어 있어야 올바르다.
    # 시간 복잡도: O(n^2) (n은 s의 길이, 회전 n가지마다 O(n) 검사)
    opener_of = {")": "(", "]": "[", "}": "{"}

    def is_valid(brackets):
        stack = []
        for bracket in brackets:
            if bracket not in opener_of:
                stack.append(bracket)
            elif not stack or stack.pop() != opener_of[bracket]:
                return False
        return not stack

    return sum(is_valid(s[shift:] + s[:shift]) for shift in range(len(s)))
