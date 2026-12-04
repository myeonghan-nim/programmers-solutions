from collections import Counter


def count_letter_pairs(text):
    text = text.lower()
    pairs = (text[i : i + 2] for i in range(len(text) - 1))
    return Counter(pair for pair in pairs if pair.isalpha())


def solution(str1, str2):
    # 두 문자열을 두 글자씩 끊어 Counter(다중집합)로 만든다. Counter의 &는 원소별 개수의 최솟값을, |는 최댓값을 남기므로 문제에서 정의한 다중집합의 교집합, 합집합과 같다.
    # 시간 복잡도: O(len(str1) + len(str2))
    pairs1 = count_letter_pairs(str1)
    pairs2 = count_letter_pairs(str2)
    union_size = sum((pairs1 | pairs2).values())
    if union_size == 0:
        return 65536
    return sum((pairs1 & pairs2).values()) * 65536 // union_size
