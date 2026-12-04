from collections import deque


def solution(cache_size, cities):
    # LRU 캐시를 덱으로 흉내 낸다. 왼쪽 끝이 가장 오래전에 쓴 도시, 오른쪽 끝이 방금 쓴 도시가 되도록, 도시를 쓸 때마다 (있으면 꺼낸 뒤) 오른쪽 끝에 다시 넣는다.
    # maxlen을 넘겨 넣으면 덱이 왼쪽 끝을 스스로 버리므로 가장 오래된 도시가 밀려나고, cache_size가 0이면 아무것도 담기지 않아 매번 miss가 된다.
    # 시간 복잡도: O(len(cities) * cache_size)
    cache = deque(maxlen=cache_size)
    answer = 0
    for city in cities:
        city = city.lower()
        if city in cache:
            cache.remove(city)
            answer += 1
        else:
            answer += 5
        cache.append(city)
    return answer
