def solution(num_str):
    # 문자열은 글자 단위로 순회되므로 나눗셈으로 자릿수를 떼어 낼 필요 없이 한 글자씩 정수로 바꿔 더한다
    # 시간 복잡도: O(n), n은 num_str의 길이
    return sum(int(digit) for digit in num_str)
