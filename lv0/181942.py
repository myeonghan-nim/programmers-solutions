def solution(str1, str2):
    # 두 문자열의 길이가 같다고 주어지므로 zip으로 짝지어도 남는 글자가 없다
    return ''.join(a + b for a, b in zip(str1, str2))
