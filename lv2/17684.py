from string import ascii_uppercase


def solution(msg):
    # 글자를 하나씩 붙여 보며 사전에 있는 동안 단어(word)를 늘리고, 없는 단어가 되는 순간 지금까지의 단어 색인을 출력한 뒤 그 새 단어를 사전에 등록한다.
    # 사전에 등록된 단어는 마지막 글자를 뗀 단어도 항상 사전에 있으므로(w가 있을 때만 w+c를 등록한다), 한 글자씩 늘려 가도 '가장 긴 일치'를 놓치지 않는다.
    # 시간 복잡도: O(len(msg) * 가장 긴 사전 단어의 길이)
    index_of = {letter: index for index, letter in enumerate(ascii_uppercase, 1)}
    answer = []
    word = ""
    for letter in msg:
        if word + letter in index_of:
            word += letter
            continue
        answer.append(index_of[word])
        index_of[word + letter] = len(index_of) + 1
        word = letter
    answer.append(index_of[word])
    return answer
