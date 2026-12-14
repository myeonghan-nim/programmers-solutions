using System;
using System.Collections.Generic;

public class Solution {
    private int n;
    private List<int>[] edgesAt;  // 지점마다 붙은 도로 번호(0부터)
    private int[,] roads;

    public int[] solution(int n, int[,] roads) {
        // 교통량을 0으로 줄였을 때 1→u→v→n이 기존 최단 시간보다 짧아지면 시간이 줄 수 있고, 모든 최단 경로가 지나는 도로는 교통량이 늘면 시간이 는다. 최단 경로 도로마다 구간 (dist1[u], dist1[v])를 잡으면 다른 도로의 구간과 겹치지 않는 도로가 모든 최단 경로가 지나는 도로다.
        // 시간 복잡도: O(m log m)
        this.n = n;
        this.roads = roads;
        int m = roads.GetLength(0);
        edgesAt = new List<int>[n + 1];
        for (int v = 1; v <= n; v++) {
            edgesAt[v] = new List<int>();
        }
        for (int e = 0; e < m; e++) {
            edgesAt[roads[e, 0]].Add(e);
            edgesAt[roads[e, 1]].Add(e);
        }
        long[] fromStart = Dijkstra(1);
        long[] fromEnd = Dijkstra(n);
        long shortest = fromStart[n];

        var changeable = new bool[m];
        var intervals = new List<long[]>();  // 최단 경로 위 도로의 (시작 거리, 끝 거리, 도로 번호)
        for (int e = 0; e < m; e++) {
            int u = roads[e, 0], v = roads[e, 1];
            long length = roads[e, 2], weight = (long)roads[e, 2] + roads[e, 3];
            if (Math.Min(fromStart[u] + fromEnd[v], fromStart[v] + fromEnd[u]) + length < shortest) {
                changeable[e] = true;
            }
            if (fromStart[u] + weight + fromEnd[v] == shortest) {
                intervals.Add(new long[] { fromStart[u], fromStart[v], e });
            }
            if (fromStart[v] + weight + fromEnd[u] == shortest) {
                intervals.Add(new long[] { fromStart[v], fromStart[u], e });
            }
        }
        intervals.Sort((p, q) => p[0] != q[0] ? p[0].CompareTo(q[0]) : p[1].CompareTo(q[1]));
        // 시작 거리순으로 보며, 앞 구간들의 끝과 바로 다음 구간의 시작이 모두 겹치지 않으면 혼자 지나는 구간이다
        long maxEnd = -1;
        for (int i = 0; i < intervals.Count; i++) {
            long start = intervals[i][0], end = intervals[i][1];
            if (maxEnd <= start && (i + 1 == intervals.Count || intervals[i + 1][0] >= end)) {
                changeable[(int)intervals[i][2]] = true;
            }
            maxEnd = Math.Max(maxEnd, end);
        }

        var answer = new List<int>();
        for (int e = 0; e < m; e++) {
            if (changeable[e]) {
                answer.Add(e + 1);
            }
        }
        if (answer.Count == 0) {
            answer.Add(-1);
        }
        return answer.ToArray();
    }

    private long[] Dijkstra(int source) {
        var dist = new long[n + 1];
        for (int v = 1; v <= n; v++) {
            dist[v] = long.MaxValue;
        }
        dist[source] = 0;
        var heap = new MinHeap();
        heap.Push(0, source);
        while (heap.Count > 0) {
            long d;
            int v;
            heap.Pop(out d, out v);
            if (d > dist[v]) {
                continue;
            }
            foreach (int e in edgesAt[v]) {
                int w = roads[e, 0] == v ? roads[e, 1] : roads[e, 0];
                long next = d + roads[e, 2] + roads[e, 3];
                if (next < dist[w]) {
                    dist[w] = next;
                    heap.Push(next, w);
                }
            }
        }
        return dist;
    }

    // (거리, 지점)을 거리 오름차순으로 꺼내는 이진 힙
    private class MinHeap {
        private List<long> keys = new List<long>();
        private List<int> values = new List<int>();

        public int Count {
            get { return keys.Count; }
        }

        public void Push(long key, int value) {
            keys.Add(key);
            values.Add(value);
            int i = keys.Count - 1;
            while (i > 0 && keys[(i - 1) / 2] > keys[i]) {
                Swap(i, (i - 1) / 2);
                i = (i - 1) / 2;
            }
        }

        public void Pop(out long key, out int value) {
            key = keys[0];
            value = values[0];
            int last = keys.Count - 1;
            Swap(0, last);
            keys.RemoveAt(last);
            values.RemoveAt(last);
            int i = 0;
            while (true) {
                int smallest = i, left = 2 * i + 1, right = 2 * i + 2;
                if (left < keys.Count && keys[left] < keys[smallest]) {
                    smallest = left;
                }
                if (right < keys.Count && keys[right] < keys[smallest]) {
                    smallest = right;
                }
                if (smallest == i) {
                    break;
                }
                Swap(i, smallest);
                i = smallest;
            }
        }

        private void Swap(int i, int j) {
            long key = keys[i];
            keys[i] = keys[j];
            keys[j] = key;
            int value = values[i];
            values[i] = values[j];
            values[j] = value;
        }
    }
}
