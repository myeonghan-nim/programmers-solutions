using System;
using System.Collections.Generic;

public class Solution {
    private const long Mod = 998244353;
    private int[] a;

    public int solution(int q, int[] a) {
        // 각 위치 i는 x = a[i]인 쿼리에 덮여야 하므로 덮이지 않는 위치 집합 S로 포함배제한다: 답 = Σ (-1)^|S| (T - C(S))^q. C(S)는 최솟값 위치가 S에 걸린 구간 수라 최솟값 기준으로 나누며 C별 합을 다항식으로 모은다.
        // 시간 복잡도: O(n^5) 이하 (n = 50, 다항식 차수 최대 1275)
        this.a = a;
        int n = a.Length;
        long[] signedCount = Solve(0, n - 1);

        long total = 0;  // T: 모든 구간의 최솟값 합 (쿼리는 x ≤ 구간 최솟값이어야 하므로 S가 없을 때 쓸 수 있는 쿼리 수)
        for (int l = 0; l < n; l++) {
            int minimum = int.MaxValue;
            for (int r = l; r < n; r++) {
                minimum = Math.Min(minimum, a[r]);
                total += minimum;
            }
        }

        long answer = 0;
        for (int c = 0; c < signedCount.Length; c++) {
            if (signedCount[c] != 0) {
                answer = (answer + signedCount[c] * Power((total - c) % Mod, q)) % Mod;
            }
        }
        return (int)answer;
    }

    // [left, right] 안의 S마다 (-1)^|S|를 C(S) 차수에 더한 다항식 (C는 이 범위 안의 구간만 센다)
    private long[] Solve(int left, int right) {
        if (left > right) {
            return new long[] { 1 };
        }
        int minimum = int.MaxValue;
        for (int i = left; i <= right; i++) {
            minimum = Math.Min(minimum, a[i]);
        }
        var minPositions = new List<int>();
        for (int i = left; i <= right; i++) {
            if (a[i] == minimum) {
                minPositions.Add(i);
            }
        }

        // 최솟값 위치 사이의 틈 안 구간들은 S의 최솟값 위치 선택과 무관하므로 따로 곱한다
        long[] result = { 1 };
        int previous = left - 1;
        foreach (int p in minPositions) {
            result = Multiply(result, Solve(previous + 1, p - 1));
            previous = p;
        }
        result = Multiply(result, Solve(previous + 1, right));

        // 최솟값 위치를 품은 구간은 S에 고른 최솟값 위치를 하나라도 품으면 센다. 고른 위치들 사이의 빈 구간 수(free)를 차수로 모은다
        int all = Triangle(right - left + 1);
        var endingAt = new List<long[]>();  // endingAt[j]: 마지막으로 고른 위치가 minPositions[j]인 경우
        for (int j = 0; j < minPositions.Count; j++) {
            var current = new long[all + 1];
            current[Triangle(minPositions[j] - left)] = Mod - 1;
            for (int i = 0; i < j; i++) {
                AddShifted(current, endingAt[i], Triangle(minPositions[j] - minPositions[i] - 1), Mod - 1);
            }
            endingAt.Add(current);
        }
        var free = new long[all + 1];
        free[all] = 1;  // 하나도 고르지 않은 경우
        for (int j = 0; j < minPositions.Count; j++) {
            AddShifted(free, endingAt[j], Triangle(right - minPositions[j]), 1);
        }
        var counted = new long[all + 1];
        for (int w = 0; w <= all; w++) {
            counted[all - w] = free[w];
        }
        return Multiply(result, counted);
    }

    private static int Triangle(int length) {
        return length * (length + 1) / 2;
    }

    // target[w + shift] += factor * source[w]
    private static void AddShifted(long[] target, long[] source, int shift, long factor) {
        for (int w = 0; w + shift < target.Length && w < source.Length; w++) {
            if (source[w] != 0) {
                target[w + shift] = (target[w + shift] + factor * source[w]) % Mod;
            }
        }
    }

    private static long[] Multiply(long[] p, long[] q) {
        var product = new long[p.Length + q.Length - 1];
        for (int i = 0; i < p.Length; i++) {
            if (p[i] == 0) {
                continue;
            }
            for (int j = 0; j < q.Length; j++) {
                product[i + j] = (product[i + j] + p[i] * q[j]) % Mod;
            }
        }
        return product;
    }

    private static long Power(long baseValue, int exponent) {
        long result = 1;
        baseValue %= Mod;
        while (exponent > 0) {
            if ((exponent & 1) == 1) {
                result = result * baseValue % Mod;
            }
            baseValue = baseValue * baseValue % Mod;
            exponent >>= 1;
        }
        return result;
    }
}
