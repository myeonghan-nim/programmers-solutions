def solution(str1, str2):
    # 두 문자열의 길이가 같다고 주어지므로 zip으로 짝지어도 남는 글자가 없다
    # 시간 복잡도: O(n), n은 str1의 길이
    return ''.join(a + b for a, b in zip(str1, str2))
