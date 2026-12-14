using System;
using System.Collections.Generic;

public class Solution {
    public int solution(int[,] t) {
        // 각 점을 1번 또는 2번 방문하는 경로는 척추 경로에, 척추 점마다 다녀오는 곁가지(갈라지지 않는 한 줄)를 하나까지 붙인 모양이다. 척추를 고르고 척추 점마다 척추가 아닌 방향의 가장 긴 한 줄을 붙인 크기의 최댓값을 트리 DP로 구한다.
        // 시간 복잡도: O(n)
        int n = t.GetLength(0) + 1;
        var adjacent = new List<int>[n];
        for (int v = 0; v < n; v++) {
            adjacent[v] = new List<int>();
        }
        for (int i = 0; i < n - 1; i++) {
            adjacent[t[i, 0]].Add(t[i, 1]);
            adjacent[t[i, 1]].Add(t[i, 0]);
        }

        // 깊이가 20만까지 갈 수 있어 재귀 대신 BFS 순서로 처리한다
        var parent = new int[n];
        var order = new List<int> { 0 };
        parent[0] = -1;
        for (int k = 0; k < order.Count; k++) {
            int v = order[k];
            foreach (int w in adjacent[v]) {
                if (w != parent[v]) {
                    parent[w] = v;
                    order.Add(w);
                }
            }
        }

        var height = new int[n];  // v에서 아래로 내려가는 가장 긴 한 줄의 점 수
        var spine = new int[n];   // v를 맨 위 끝으로 하고 아래로 내려가는 척추와 곁가지의 최대 점 수
        var up = new int[n];      // v에서 부모 쪽으로 가는 가장 긴 한 줄의 점 수(v 제외)
        for (int k = n - 1; k >= 0; k--) {
            int v = order[k];
            int[] tallest = TopTwoHeights(v, parent, adjacent[v], height);
            height[v] = 1 + tallest[0];
            int best = tallest[0];  // 척추를 더 내리지 않고 곁가지만 붙이는 경우
            foreach (int c in adjacent[v]) {
                if (c != parent[v]) {
                    int leg = c == tallest[1] ? tallest[2] : tallest[0];
                    best = Math.Max(best, spine[c] + leg);
                }
            }
            spine[v] = 1 + best;
        }
        foreach (int v in order) {
            int[] tallest = TopTwoHeights(v, parent, adjacent[v], height);
            foreach (int c in adjacent[v]) {
                if (c != parent[v]) {
                    up[c] = 1 + Math.Max(up[v], c == tallest[1] ? tallest[2] : tallest[0]);
                }
            }
        }

        // v를 척추의 맨 위 점으로 두고, 척추로 쓸 자식 0개에서 2개와 남은 방향 중 가장 긴 곁가지를 고른다
        int answer = 0;
        for (int v = 0; v < n; v++) {
            var bySpine = new List<int>();
            var byHeight = new List<int>();
            foreach (int c in adjacent[v]) {
                if (c != parent[v]) {
                    InsertTop3(bySpine, c, spine);
                    InsertTop3(byHeight, c, height);
                }
            }
            answer = Math.Max(answer, 1 + Leg(-1, -1, byHeight, height, up[v]));
            for (int i = 0; i < bySpine.Count; i++) {
                int first = bySpine[i];
                answer = Math.Max(answer, 1 + spine[first] + Leg(first, -1, byHeight, height, up[v]));
                for (int j = i + 1; j < bySpine.Count; j++) {
                    int second = bySpine[j];
                    answer = Math.Max(answer, 1 + spine[first] + spine[second] + Leg(first, second, byHeight, height, up[v]));
                }
            }
        }
        return answer;
    }

    // 쓰지 않은 방향(부모 쪽 포함) 중 가장 긴 한 줄의 점 수
    private static int Leg(int first, int second, List<int> byHeight, int[] height, int upward) {
        int leg = upward;
        foreach (int c in byHeight) {
            if (c != first && c != second) {
                leg = Math.Max(leg, height[c]);
            }
        }
        return leg;
    }

    // 자식 중 key가 큰 3개를 내림차순으로 유지한다
    private static void InsertTop3(List<int> top, int child, int[] key) {
        int index = top.Count;
        while (index > 0 && key[top[index - 1]] < key[child]) {
            index--;
        }
        if (index < 3) {
            top.Insert(index, child);
            if (top.Count > 3) {
                top.RemoveAt(3);
            }
        }
    }

    // {가장 긴 자식 높이, 그 자식 번호, 두 번째로 긴 자식 높이} (자식이 없으면 0, -1, 0)
    private static int[] TopTwoHeights(int v, int[] parent, List<int> neighbors, int[] height) {
        int first = 0, firstChild = -1, second = 0;
        foreach (int c in neighbors) {
            if (c == parent[v]) {
                continue;
            }
            if (height[c] > first) {
                second = first;
                first = height[c];
                firstChild = c;
            } else if (height[c] > second) {
                second = height[c];
            }
        }
        return new[] { first, firstChild, second };
    }
}
