def solution(number, k):
    # 자릿수가 같으면 앞자리가 클수록 큰 수다. 그래서 숫자를 앞에서부터 스택에 쌓되, 새 숫자가 스택 맨 위보다 크면 지울 수 있는 횟수가 남은 동안 맨 위를 지운다(작은 수를 앞자리에서 밀어낸다).
    # 시간 복잡도: O(len(number)) (각 숫자는 스택에 한 번 들어가고 많아야 한 번 나온다)
    kept = []
    removable = k
    for digit in number:
        while removable and kept and kept[-1] < digit:
            kept.pop()
            removable -= 1
        kept.append(digit)
    # "4321"처럼 뒤로 갈수록 작아지면 지울 횟수가 남는다. 이때는 가장 작은 뒤쪽 숫자들을 잘라 낸다.
    return "".join(kept[: len(number) - k])
