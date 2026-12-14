using System;
using System.Collections.Generic;

public class Solution {
    public long solution(string s) {
        // [l, r]의 아름다움은 양 끝이 다르면 r - l, 같은 글자 c면 r - l - min(양 끝 c 연속 길이), 전부 같으면 0이다. 그래서 전체 r - l 합에서 같은 글자 덩어리 쌍의 min 합과 덩어리 안 합을 빼고, 쌍은 덩어리 길이별로 묶어 센다.
        // 시간 복잡도: O(n) (한 글자의 서로 다른 덩어리 길이는 √(2n)개 이하라 길이 쌍도 O(n)개)
        int n = s.Length;
        long total = SpanSum(n);

        var runCounts = new Dictionary<int, long>[26];  // 글자별 {덩어리 길이: 개수}
        for (int c = 0; c < 26; c++) {
            runCounts[c] = new Dictionary<int, long>();
        }
        for (int i = 0; i < n;) {
            int j = i;
            while (j < n && s[j] == s[i]) {
                j++;
            }
            int length = j - i;
            total -= SpanSum(length);
            Dictionary<int, long> counts = runCounts[s[i] - 'a'];
            counts[length] = (counts.ContainsKey(length) ? counts[length] : 0) + 1;
            i = j;
        }

        foreach (Dictionary<int, long> counts in runCounts) {
            // 순서 있는 쌍 전체에서 자기 자신과의 쌍을 빼고 2로 나누면 앞뒤가 정해진 서로 다른 덩어리 쌍이 된다
            long allPairs = 0, selfPairs = 0;
            foreach (KeyValuePair<int, long> x in counts) {
                foreach (KeyValuePair<int, long> y in counts) {
                    allPairs += MinSum(x.Key, y.Key) * x.Value * y.Value;
                }
                selfPairs += MinSum(x.Key, x.Key) * x.Value;
            }
            total -= (allPairs - selfPairs) / 2;
        }
        return total;
    }

    // 길이 length인 문자열의 모든 부분문자열 [l, r]에 대한 r - l의 합
    private static long SpanSum(long length) {
        // Σ_{L=1..length} (length - L + 1)(L - 1) = (length - 1) length (length + 1) / 6
        return (length - 1) * length * (length + 1) / 6;
    }

    // Σ_{a=1..p} Σ_{b=1..q} min(a, b)
    private static long MinSum(long p, long q) {
        if (p > q) {
            long temp = p;
            p = q;
            q = temp;
        }
        long sumA = p * (p + 1) / 2;
        long sumSquares = p * (p + 1) * (2 * p + 1) / 6;
        // a ≤ p ≤ q 이므로 Σ_b min(a, b) = a(a+1)/2 + a(q - a)
        return (sumSquares + sumA) / 2 + q * sumA - sumSquares;
    }
}
