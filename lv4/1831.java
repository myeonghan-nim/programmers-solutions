public class Solution {
    public int solution(int n) {
        // 문자열을 뒤에서부터 거꾸로 만든다. +는 1을 빼고, *는 3으로 나누어떨어지고 뒤에 짝이 될 + 두 개가 남아 있을 때만 3으로 나눈다. 1에 도착했을 때 남은 +가 없으면 올바른 문자열 하나다.
        // 시간 복잡도: O(재귀 호출 수) (plus가 2·log3(n)을 넘지 않도록 가지치기해서, n = 2^31-1에서도 재귀 호출은 약 300만 번이다)
        return count(n, 0);
    }

    // plus: 뒤에서 지나온 + 중 아직 *와 짝짓지 못한 개수
    private int count(long n, int plus) {
        if (n == 1) {
            return plus == 0 ? 1 : 0;
        }
        // 남은 + 를 모두 짝지으려면 *가 plus / 2개 더 필요하고, 그러면 n은 3^(plus / 2) 이상이어야 한다.
        long need = 1;
        for (int i = 0; i < plus / 2 && need <= n; i++) {
            need *= 3;
        }
        if (need > n) {
            return 0;
        }

        int ways = count(n - 1, plus + 1);
        if (n % 3 == 0 && plus >= 2) {
            ways += count(n / 3, plus - 2);
        }
        return ways;
    }
}
