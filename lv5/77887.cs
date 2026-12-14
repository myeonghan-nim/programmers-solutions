using System;
using System.Collections.Generic;

public class Solution {
    // 암시적 트립: 노드 k는 배열 칸 하나이고, 중위 순서가 HLD 번호 순서다
    private double[] priority;
    private long[] value, sum;
    private int[] count, leftChild, rightChild;

    public long[] solution(int[] values, int[,] edges, int[,] queries) {
        // HLD 번호를 매기면 루트→u 경로는 연속 구간 O(log n)개, 서브트리는 연속 구간 하나다. 2번 쿼리는 각 구간에서 맨 아래 값을 빼고 맨 위에 윗구간에서 빠진 값(맨 처음은 w)을 끼우는 일이라, 값 배열을 암시적 트립으로 관리한다.
        // 시간 복잡도: O((n + q) log² n)
        int n = values.Length;
        var adjacent = new List<int>[n + 1];
        for (int v = 1; v <= n; v++) {
            adjacent[v] = new List<int>();
        }
        for (int i = 0; i < edges.GetLength(0); i++) {
            adjacent[edges[i, 0]].Add(edges[i, 1]);
            adjacent[edges[i, 1]].Add(edges[i, 0]);
        }

        // 깊이가 10만까지 갈 수 있어 재귀 대신 BFS 순서로 부모와 서브트리 크기를 구한다
        var parent = new int[n + 1];
        var order = new List<int> { 1 };
        parent[1] = -1;
        for (int k = 0; k < order.Count; k++) {
            int v = order[k];
            foreach (int w in adjacent[v]) {
                if (w != parent[v]) {
                    parent[w] = v;
                    order.Add(w);
                }
            }
        }
        var size = new int[n + 1];
        var heavy = new int[n + 1];
        for (int k = n - 1; k >= 0; k--) {
            int v = order[k];
            size[v]++;
            if (parent[v] > 0) {
                size[parent[v]] += size[v];
            }
        }
        for (int v = 1; v <= n; v++) {
            heavy[v] = -1;
            foreach (int w in adjacent[v]) {
                if (w != parent[v] && (heavy[v] < 0 || size[w] > size[heavy[v]])) {
                    heavy[v] = w;
                }
            }
        }

        // 무거운 자식을 먼저 번호 매기면 사슬은 연속이고 서브트리는 [position, position + size - 1]이다
        var position = new int[n + 1];
        var head = new int[n + 1];
        int next = 0;
        var stack = new Stack<int[]>();
        stack.Push(new[] { 1, 1 });
        while (stack.Count > 0) {
            int[] top = stack.Pop();
            int v = top[0];
            position[v] = next++;
            head[v] = top[1];
            foreach (int w in adjacent[v]) {
                if (w != parent[v] && w != heavy[v]) {
                    stack.Push(new[] { w, w });
                }
            }
            if (heavy[v] > 0) {
                stack.Push(new[] { heavy[v], top[1] });
            }
        }

        var random = new Random(20231214);
        priority = new double[n];
        value = new long[n];
        sum = new long[n];
        count = new int[n];
        leftChild = new int[n];
        rightChild = new int[n];
        for (int v = 1; v <= n; v++) {
            value[position[v]] = values[v - 1];
        }
        int root = -1;
        for (int k = 0; k < n; k++) {
            priority[k] = random.NextDouble();
            leftChild[k] = rightChild[k] = -1;
            Update(k);
            root = Merge(root, k);
        }

        var answer = new List<long>();
        var segments = new List<int[]>();
        for (int i = 0; i < queries.GetLength(0); i++) {
            int u = queries[i, 0], w = queries[i, 1];
            int before, middle, after, picked, rest;
            if (w == -1) {
                Split(root, position[u], out before, out rest);
                Split(rest, size[u], out middle, out after);
                answer.Add(sum[middle]);
                root = Merge(before, Merge(middle, after));
                continue;
            }

            segments.Clear();
            for (int v = u; v != -1; v = parent[head[v]]) {
                segments.Add(new[] { position[head[v]], position[v] });
            }
            long incoming = w;
            for (int s = segments.Count - 1; s >= 0; s--) {
                int low = segments[s][0], high = segments[s][1];
                Split(root, low, out before, out rest);
                Split(rest, high - low, out middle, out rest);
                Split(rest, 1, out picked, out after);
                // 구간 맨 아래 칸(picked)의 값을 빼서 다음 구간으로 넘기고, 그 칸을 들어온 값으로 바꿔 구간 맨 위에 다시 끼운다
                long removed = value[picked];
                value[picked] = incoming;
                Update(picked);
                root = Merge(before, Merge(picked, Merge(middle, after)));
                incoming = removed;
            }
        }
        return answer.ToArray();
    }

    private void Update(int t) {
        count[t] = 1;
        sum[t] = value[t];
        if (leftChild[t] >= 0) {
            count[t] += count[leftChild[t]];
            sum[t] += sum[leftChild[t]];
        }
        if (rightChild[t] >= 0) {
            count[t] += count[rightChild[t]];
            sum[t] += sum[rightChild[t]];
        }
    }

    private int Merge(int a, int b) {
        if (a < 0) {
            return b;
        }
        if (b < 0) {
            return a;
        }
        if (priority[a] > priority[b]) {
            rightChild[a] = Merge(rightChild[a], b);
            Update(a);
            return a;
        }
        leftChild[b] = Merge(a, leftChild[b]);
        Update(b);
        return b;
    }

    // t를 앞쪽 k칸(first)과 나머지(second)로 나눈다
    private void Split(int t, int k, out int first, out int second) {
        if (t < 0) {
            first = second = -1;
            return;
        }
        int leftCount = leftChild[t] >= 0 ? count[leftChild[t]] : 0;
        if (k <= leftCount) {
            int part;
            Split(leftChild[t], k, out first, out part);
            leftChild[t] = part;
            Update(t);
            second = t;
        } else {
            int part;
            Split(rightChild[t], k - leftCount - 1, out part, out second);
            rightChild[t] = part;
            Update(t);
            first = t;
        }
    }
}
