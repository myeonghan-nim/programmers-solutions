def solution(str1, str2):
    # 포함 여부를 참/거짓이 아닌 1과 2로 돌려줘야 하므로 in의 결과를 조건식으로 바꾼다. 찾는 방향은 str1 안의 str2다
    # 시간 복잡도: O(n * m), n과 m은 str1과 str2의 길이
    return 1 if str2 in str1 else 2
