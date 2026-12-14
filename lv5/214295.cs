using System;
using System.Collections.Generic;

public class Solution {
    private long[] boundaries;  // 압축한 j 좌표: 칸 k는 [boundaries[k], boundaries[k+1]-1]
    private int[] cover;
    private long[] emptyCount, emptySum;  // 노드 구간에서 덮이지 않은 j의 개수와 합
    private long[] fullCount, fullSum;

    public long solution(int n, int m, int[,] tests) {
        // (u, v) = (a+b, a-b)로 45도 돌리면 마름모가 축에 나란한 정사각형이 되어, 도달 기록은 직사각형 교집합, 미도달 기록은 빼는 직사각형이다. 원래 격자는 기울어진 창이 되므로 스위핑하며 창 안의 빈 칸 수를 더한다.
        // 시간 복잡도: O(k log k) (k는 tests의 길이)
        // u와 v의 홀짝이 같아야 (a, b)가 정수이므로 u = 2i + r, v = 2j + r 로 나눠 r = 0, 1을 따로 센다
        return CountClass(n, m, tests, 0) + CountClass(n, m, tests, 1);
    }

    private long CountClass(long n, long m, int[,] tests, long r) {
        // 격자 안의 칸만 보도록 i, j 범위를 먼저 격자를 감싸는 범위로 잡는다
        long iLow = CeilDiv(-r, 2), iHigh = FloorDiv(n + m - r, 2);
        long jLow = CeilDiv(-m - r, 2), jHigh = FloorDiv(n - r, 2);
        var holes = new List<long[]>();
        for (int t = 0; t < tests.GetLength(0); t++) {
            long x = tests[t, 0], y = tests[t, 1], d = tests[t, 2];
            long i0 = CeilDiv(x + y - d - r, 2), i1 = FloorDiv(x + y + d - r, 2);
            long j0 = CeilDiv(x - y - d - r, 2), j1 = FloorDiv(x - y + d - r, 2);
            if (tests[t, 3] == 1) {
                iLow = Math.Max(iLow, i0);
                iHigh = Math.Min(iHigh, i1);
                jLow = Math.Max(jLow, j0);
                jHigh = Math.Min(jHigh, j1);
            } else {
                holes.Add(new long[] { i0, i1, j0, j1 });
            }
        }
        if (iLow > iHigh || jLow > jHigh) {
            return 0;
        }

        var rectangles = new List<long[]>();
        var jValues = new List<long> { jLow, jHigh + 1 };
        foreach (long[] hole in holes) {
            long i0 = Math.Max(hole[0], iLow), i1 = Math.Min(hole[1], iHigh);
            long j0 = Math.Max(hole[2], jLow), j1 = Math.Min(hole[3], jHigh);
            if (i0 <= i1 && j0 <= j1) {
                rectangles.Add(new long[] { i0, i1, j0, j1 });
                jValues.Add(j0);
                jValues.Add(j1 + 1);
            }
        }
        boundaries = SortedUnique(jValues);
        int cells = boundaries.Length - 1;
        cover = new int[4 * cells];
        emptyCount = new long[4 * cells];
        emptySum = new long[4 * cells];
        fullCount = new long[4 * cells];
        fullSum = new long[4 * cells];
        Build(1, 0, cells - 1);

        // 이벤트: i에서 j칸 구간 [first, last]의 덮임을 delta만큼 바꾼다
        var events = new List<long[]>();
        var cuts = new List<long> { iLow, iHigh + 1 };
        foreach (long[] rect in rectangles) {
            long first = Array.BinarySearch(boundaries, rect[2]);
            long last = Array.BinarySearch(boundaries, rect[3] + 1) - 1;
            events.Add(new long[] { rect[0], first, last, 1 });
            events.Add(new long[] { rect[1] + 1, first, last, -1 });
            cuts.Add(rect[0]);
            cuts.Add(rect[1] + 1);
        }
        events.Sort((p, q) => p[0].CompareTo(q[0]));

        // 칸 i에서 가능한 j는 [max(아래 직선들), min(위 직선들)]이다. 직선은 (기울기, 절편)
        long[,] lowLines = { { 0, jLow }, { -1, -r }, { 1, -m } };
        long[,] highLines = { { 0, jHigh }, { -1, n - r }, { 1, 0 } };
        // 직선끼리 만나는 곳에서 구간을 끊으면 각 구간에서 하한과 상한이 직선 하나씩으로 정해진다
        foreach (long[,] lines in new[] { lowLines, highLines }) {
            for (int p = 0; p < 3; p++) {
                for (int q = p + 1; q < 3; q++) {
                    long slopeGap = lines[p, 0] - lines[q, 0];
                    if (slopeGap == 0) {
                        continue;
                    }
                    long meet = FloorDiv(lines[q, 1] - lines[p, 1], slopeGap);
                    cuts.Add(meet);
                    cuts.Add(meet + 1);
                }
            }
        }
        var sortedCuts = new List<long>();
        foreach (long cut in SortedUnique(cuts)) {
            if (iLow <= cut && cut <= iHigh + 1) {
                sortedCuts.Add(cut);
            }
        }

        long total = 0;
        int nextEvent = 0;
        for (int k = 0; k + 1 < sortedCuts.Count; k++) {
            long start = sortedCuts[k], end = sortedCuts[k + 1] - 1;
            while (nextEvent < events.Count && events[nextEvent][0] <= start) {
                long[] e = events[nextEvent++];
                Update(1, 0, cells - 1, (int)e[1], (int)e[2], (int)e[3]);
            }
            int low = PickLine(lowLines, start, end, 1);
            int high = PickLine(highLines, start, end, -1);
            // 상한 - 하한 ≥ 0 인 i만 남긴다 (둘 다 직선이라 구간 하나)
            long gapSlope = highLines[high, 0] - lowLines[low, 0];
            long gapIntercept = highLines[high, 1] - lowLines[low, 1];
            if (gapSlope == 0 && gapIntercept < 0) {
                continue;
            }
            if (gapSlope > 0) {
                start = Math.Max(start, CeilDiv(-gapIntercept, gapSlope));
            } else if (gapSlope < 0) {
                end = Math.Min(end, FloorDiv(gapIntercept, -gapSlope));
            }
            if (start > end) {
                continue;
            }
            // 각 i의 빈 칸 수는 P(상한) - P(하한 - 1)이고, P(t)는 t 이하의 빈 j 개수다
            total += SumOfPrefix(highLines[high, 0], highLines[high, 1], start, end);
            total -= SumOfPrefix(lowLines[low, 0], lowLines[low, 1] - 1, start, end);
        }
        return total;
    }

    // direction이 1이면 가장 큰 직선, -1이면 가장 작은 직선 (구간 양 끝 값으로 비교)
    private static int PickLine(long[,] lines, long start, long end, int direction) {
        int best = 0;
        for (int p = 1; p < 3; p++) {
            long atStart = direction * (lines[p, 0] * start + lines[p, 1]);
            long bestAtStart = direction * (lines[best, 0] * start + lines[best, 1]);
            long atEnd = direction * (lines[p, 0] * end + lines[p, 1]);
            long bestAtEnd = direction * (lines[best, 0] * end + lines[best, 1]);
            if (atStart > bestAtStart || (atStart == bestAtStart && atEnd > bestAtEnd)) {
                best = p;
            }
        }
        return best;
    }

    // i = start..end 에 대해 P(slope * i + intercept)의 합
    private long SumOfPrefix(long slope, long intercept, long start, long end) {
        long count, sum, countBefore, sumBefore;
        if (slope == 0) {
            Prefix(intercept, out count, out sum);
            return (end - start + 1) * count;
        }
        long t1 = Math.Min(slope * start + intercept, slope * end + intercept);
        long t2 = Math.Max(slope * start + intercept, slope * end + intercept);
        // P(t1) + ... + P(t2) = (t2 - t1 + 1) * P(t1 - 1) + Σ (t2 - j + 1) (j는 t1..t2 사이의 빈 칸)
        Prefix(t1 - 1, out countBefore, out sumBefore);
        Prefix(t2, out count, out sum);
        return (t2 - t1 + 1) * countBefore + (t2 + 1) * (count - countBefore) - (sum - sumBefore);
    }

    // t 이하인 빈 j의 개수와 합
    private void Prefix(long t, out long count, out long sum) {
        count = 0;
        sum = 0;
        int node = 1, left = 0, right = boundaries.Length - 2;
        while (cover[node] == 0 && boundaries[left] <= t) {
            if (boundaries[right + 1] - 1 <= t) {
                count += emptyCount[node];
                sum += emptySum[node];
                return;
            }
            if (left == right) {
                long length = t - boundaries[left] + 1;
                count += length;
                sum += (boundaries[left] + t) * length / 2;
                return;
            }
            int mid = (left + right) / 2;
            if (boundaries[mid + 1] - 1 <= t) {
                count += emptyCount[2 * node];
                sum += emptySum[2 * node];
                node = 2 * node + 1;
                left = mid + 1;
            } else {
                node = 2 * node;
                right = mid;
            }
        }
    }

    private void Build(int node, int left, int right) {
        long low = boundaries[left], high = boundaries[right + 1] - 1;
        fullCount[node] = high - low + 1;
        fullSum[node] = (low + high) * (high - low + 1) / 2;
        emptyCount[node] = fullCount[node];
        emptySum[node] = fullSum[node];
        if (left < right) {
            int mid = (left + right) / 2;
            Build(2 * node, left, mid);
            Build(2 * node + 1, mid + 1, right);
        }
    }

    private void Update(int node, int left, int right, int first, int last, int delta) {
        if (last < left || right < first) {
            return;
        }
        if (first <= left && right <= last) {
            cover[node] += delta;
        } else {
            int mid = (left + right) / 2;
            Update(2 * node, left, mid, first, last, delta);
            Update(2 * node + 1, mid + 1, right, first, last, delta);
        }
        if (cover[node] > 0) {
            emptyCount[node] = 0;
            emptySum[node] = 0;
        } else if (left == right) {
            emptyCount[node] = fullCount[node];
            emptySum[node] = fullSum[node];
        } else {
            emptyCount[node] = emptyCount[2 * node] + emptyCount[2 * node + 1];
            emptySum[node] = emptySum[2 * node] + emptySum[2 * node + 1];
        }
    }

    private static long[] SortedUnique(List<long> values) {
        values.Sort();
        var unique = new List<long>();
        foreach (long value in values) {
            if (unique.Count == 0 || unique[unique.Count - 1] != value) {
                unique.Add(value);
            }
        }
        return unique.ToArray();
    }

    private static long FloorDiv(long p, long q) {
        long quotient = p / q;
        return p % q != 0 && (p < 0) != (q < 0) ? quotient - 1 : quotient;
    }

    private static long CeilDiv(long p, long q) {
        return -FloorDiv(-p, q);
    }
}
