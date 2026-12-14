using System;
using System.Collections.Generic;

public class Solution {
    private int rows, cols;
    private bool[] isOpen;  // 벽이 아닌 칸
    private bool[] isSnow;  // 눈이 쌓인 칸
    private int snowTotal;  // 두 눈덩이가 있는 영역의 눈 칸 수
    private int[] neighborBuffer = new int[4];
    private static readonly int[] RowStep = { -1, 1, 0, 0 };
    private static readonly int[] ColumnStep = { 0, 0, -1, 1 };

    public long solution(string[] grid) {
        // 두 눈덩이가 먹은 눈 칸 수 (x, y)는 minTotal ≤ x + y ≤ snowTotal, x ≤ maxA[y], y ≤ maxB[x]인 쌍만 가능하다(작은 격자 전수 탐색과 대조해 확인한 성질). maxA[y]는 B가 y칸 이하를 먹을 때 A의 최댓값이다.
        // 시간 복잡도: O(nm)
        rows = grid.Length;
        cols = grid[0].Length;
        isOpen = new bool[rows * cols];
        isSnow = new bool[rows * cols];
        var balls = new List<int>();
        for (int v = 0; v < rows * cols; v++) {
            char cell = grid[v / cols][v % cols];
            isOpen[v] = cell != '#';
            isSnow[v] = cell == '.';
            if (cell == 'o') {
                balls.Add(v);
            }
        }
        int a = balls[0], b = balls[1];

        int[] distanceFromA = Bfs(a, new bool[rows * cols]);
        snowTotal = 0;
        for (int v = 0; v < rows * cols; v++) {
            if (distanceFromA[v] >= 0 && isSnow[v]) {
                snowTotal++;
            }
        }
        int minTotal = distanceFromA[b] - 1;  // 두 눈덩이 사이 최단 경로의 눈 칸 수

        int[] maxA = MaxEaten(a, b);
        int[] maxB = MaxEaten(b, a);
        int[] firstA = FirstAtLeast(maxA);
        int[] firstB = FirstAtLeast(maxB);

        // 작은 쪽 크기 v마다, 큰 쪽 크기 u가 될 수 있는 구간 두 개(A가 큰 경우, B가 큰 경우)의 합집합 길이를 더한다
        long kinds = 0;
        for (int v = 0; v <= snowTotal; v++) {
            int low1 = Math.Max(Math.Max(v, minTotal - v), firstB[v]);
            int high1 = Math.Min(snowTotal - v, maxA[v]);
            int low2 = Math.Max(Math.Max(v, minTotal - v), firstA[v]);
            int high2 = Math.Min(snowTotal - v, maxB[v]);
            int length1 = Math.Max(0, high1 - low1 + 1);
            int length2 = Math.Max(0, high2 - low2 + 1);
            int overlap = Math.Max(0, Math.Min(high1, high2) - Math.Max(low1, low2) + 1);
            kinds += length1 > 0 && length2 > 0 ? length1 + length2 - overlap : length1 + length2;
        }
        return kinds;
    }

    // maxEaten[y] = blocker가 y칸 이하를 먹을 때 mover가 먹을 수 있는 최대 칸 수(불가능하면 -1)
    private int[] MaxEaten(int mover, int blocker) {
        int size = rows * cols;
        var onlyBlocker = new bool[size];
        onlyBlocker[blocker] = true;
        int[] sideDistance = Bfs(mover, onlyBlocker);
        var inSide = new bool[size];  // blocker를 지나지 않고 mover가 닿는 칸
        for (int v = 0; v < size; v++) {
            inSide[v] = sideDistance[v] >= 0;
        }

        var best = new int[snowTotal + 1];
        // mover 쪽이 한 줄 통로가 아니면(분기점이나 고리가 있으면) blocker가 그곳으로 비켜 주어 공짜로 추월할 수 있다
        for (int v = 0; v < size; v++) {
            if (!inSide[v] && v != blocker) {
                continue;
            }
            int degree = 0;
            int count = Neighbors(v);
            for (int i = 0; i < count; i++) {
                int w = neighborBuffer[i];
                if (inSide[w] || w == blocker) {
                    degree++;
                }
            }
            if (degree > 2 || (v == blocker && degree > 1)) {
                for (int y = 0; y <= snowTotal; y++) {
                    best[y] = snowTotal;
                }
                return best;
            }
        }

        int[] cutLoss = CutLoss(mover);
        int[] blockerDistance = Bfs(blocker, inSide);
        for (int y = 0; y <= snowTotal; y++) {
            best[y] = -1;
        }
        int swapCost = int.MaxValue;
        for (int q = 0; q < size; q++) {
            int d = blockerDistance[q];
            if (d < 0) {
                continue;
            }
            // blocker가 최단 경로로 q까지 가서 멈추면, 지나온 칸과 q로 끊기는 영역을 mover가 못 먹는다
            int eaten = snowTotal - (isSnow[q] ? 1 : 0) - cutLoss[q] - Math.Max(d - 1, 0);
            best[d] = Math.Max(best[d], eaten);
            // 이웃이 셋 이상인 칸에서 blocker가 옆 칸 하나를 더 먹고 비켜 주면 mover가 추월해 나머지를 모두 먹는다
            if (Neighbors(q) >= 3) {
                swapCost = Math.Min(swapCost, d + 1);
            }
        }
        if (swapCost <= snowTotal) {
            best[swapCost] = Math.Max(best[swapCost], snowTotal - swapCost);
        }
        for (int y = 1; y <= snowTotal; y++) {
            best[y] = Math.Max(best[y], best[y - 1]);
        }
        return best;
    }

    // cutLoss[q] = q를 지웠을 때 root와 끊기는 눈 칸 수 (단절점 DFS를 재귀 없이 스택으로 돈다)
    private int[] CutLoss(int root) {
        int size = rows * cols;
        var discovered = new int[size];
        var low = new int[size];
        var parent = new int[size];
        var snowBelow = new int[size];  // DFS 트리에서 v 아래의 눈 칸 수
        var nextDirection = new int[size];
        var cutLoss = new int[size];
        for (int v = 0; v < size; v++) {
            discovered[v] = -1;
        }

        int timer = 0;
        var stack = new Stack<int>();
        discovered[root] = low[root] = timer++;
        parent[root] = -1;
        stack.Push(root);
        while (stack.Count > 0) {
            int v = stack.Peek();
            if (nextDirection[v] < 4) {
                int w = Step(v, nextDirection[v]++);
                if (w < 0) {
                    continue;
                }
                if (discovered[w] < 0) {
                    parent[w] = v;
                    discovered[w] = low[w] = timer++;
                    snowBelow[w] = isSnow[w] ? 1 : 0;
                    stack.Push(w);
                } else if (w != parent[v]) {
                    low[v] = Math.Min(low[v], discovered[w]);
                }
                continue;
            }
            stack.Pop();
            int p = parent[v];
            if (p >= 0) {
                snowBelow[p] += snowBelow[v];
                low[p] = Math.Min(low[p], low[v]);
                if (low[v] >= discovered[p]) {
                    cutLoss[p] += snowBelow[v];
                }
            }
        }
        return cutLoss;
    }

    // first[v] = values[u] ≥ v 인 가장 작은 u (없으면 snowTotal + 1), values는 감소하지 않는다
    private int[] FirstAtLeast(int[] values) {
        var first = new int[snowTotal + 1];
        int u = 0;
        for (int v = 0; v <= snowTotal; v++) {
            while (u <= snowTotal && values[u] < v) {
                u++;
            }
            first[v] = u;
        }
        return first;
    }

    private int[] Bfs(int source, bool[] blocked) {
        var distance = new int[rows * cols];
        for (int v = 0; v < distance.Length; v++) {
            distance[v] = -1;
        }
        distance[source] = 0;
        var queue = new Queue<int>();
        queue.Enqueue(source);
        while (queue.Count > 0) {
            int v = queue.Dequeue();
            int count = Neighbors(v);
            for (int i = 0; i < count; i++) {
                int w = neighborBuffer[i];
                if (distance[w] < 0 && !blocked[w]) {
                    distance[w] = distance[v] + 1;
                    queue.Enqueue(w);
                }
            }
        }
        return distance;
    }

    // v의 이웃 칸들을 neighborBuffer에 채우고 개수를 돌려준다
    private int Neighbors(int v) {
        int count = 0;
        for (int direction = 0; direction < 4; direction++) {
            int w = Step(v, direction);
            if (w >= 0) {
                neighborBuffer[count++] = w;
            }
        }
        return count;
    }

    // v에서 direction 쪽으로 한 칸 간 칸 번호, 격자 밖이거나 벽이면 -1
    private int Step(int v, int direction) {
        int r = v / cols + RowStep[direction], c = v % cols + ColumnStep[direction];
        if (r < 0 || r >= rows || c < 0 || c >= cols || !isOpen[r * cols + c]) {
            return -1;
        }
        return r * cols + c;
    }
}
