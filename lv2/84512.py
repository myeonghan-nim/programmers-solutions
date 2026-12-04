def solution(word):
    # i번째 자리(0부터)에 어떤 모음을 놓고 시작하는 단어는, 뒤에 0글자부터 (4 - i)글자까지 붙을 수 있어 5^0 + 5^1 + ... + 5^(4 - i)개다. 첫 자리부터 781, 156, 31, 6, 1개가 된다.
    # 그래서 글자마다 그보다 앞선 모음 수만큼 이 묶음을 통째로 건너뛰고, 그 글자까지만 쓴 단어 자신의 1을 더해 간다.
    # 시간 복잡도: O(len(word))
    answer = 0
    for position, vowel in enumerate(word):
        words_per_vowel = (5 ** (5 - position) - 1) // 4
        answer += "AEIOU".index(vowel) * words_per_vowel + 1
    return answer
