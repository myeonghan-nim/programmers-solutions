using System;

public class Solution {
    public int solution(int[] heights) {
        // 정렬 후 작은 절반과 큰 절반을 번갈아 놓으면 이웃 차이는 k칸 떨어진 값의 차이(k = n / 2)가 된다. 짝수면 그 최솟값이고, 홀수면 가운데 값을 사이에 끼워 가장 작은 차이 하나를 피할 수 있어 두 번째로 작은 값이다(작은 입력의 전체 순열 탐색과 대조해 확인).
        // 시간 복잡도: O(n log n)
        int[] sorted = (int[])heights.Clone();
        Array.Sort(sorted);
        int n = sorted.Length, k = n / 2;

        int smallest = int.MaxValue, secondSmallest = int.MaxValue;
        for (int i = 0; i + k < n; i++) {
            int gap = sorted[i + k] - sorted[i];
            if (gap < smallest) {
                secondSmallest = smallest;
                smallest = gap;
            } else if (gap < secondSmallest) {
                secondSmallest = gap;
            }
        }
        return n % 2 == 0 ? smallest : secondSmallest;
    }
}
