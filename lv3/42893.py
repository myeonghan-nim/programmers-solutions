import re


def solution(word, pages):
    # 정규식으로 각 페이지의 url, 외부 링크, 알파벳 단어를 뽑아 기본 점수를 구한 뒤, 링크를 따라 "기본 점수 / 외부 링크 수"를 링크된 페이지에 더한다.
    # 시간 복잡도: O(P * L), P는 페이지 수, L은 페이지 길이
    word = word.lower()
    urls, links, scores = [], [], []
    for page in pages:
        urls.append(re.findall(r'<meta property="og:url" content="(https://[^"]*)"', page)[0])
        links.append(re.findall(r'<a href="(https://[^"]*)"', page))
        # 알파벳이 아닌 모든 문자가 단어 경계이므로 숫자에 붙은 단어도 따로 센다.
        scores.append(re.findall(r"[a-z]+", page.lower()).count(word))

    index_of = {url: i for i, url in enumerate(urls)}
    matching = scores[:]
    for i, targets in enumerate(links):
        for url in targets:
            # 주어진 페이지 목록 밖으로 가는 링크는 외부 링크 수에만 들어가고 점수는 받을 곳이 없다.
            if url in index_of:
                matching[index_of[url]] += scores[i] / len(targets)

    return matching.index(max(matching))
