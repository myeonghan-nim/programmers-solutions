import java.util.HashSet;
import java.util.Set;

class Solution {
    public int solution(String numbers) {
        // 종잇조각으로 만들 수 있는 모든 길이의 순열을 숫자로 바꿔 집합에 모아 중복을 없앤 뒤, 하나씩 소수인지 나눠 본다.
        // 시간 복잡도: O(n · n! + m · √M) (n = 종잇조각 수, m = 만든 서로 다른 수의 개수, M = 그중 가장 큰 수)
        Set<Integer> found = new HashSet<>();
        boolean[] checked = new boolean[numbers.length()];
        collectNumbers(0, "", numbers.toCharArray(), found, checked);

        int primeCount = 0;
        for (int n : found) {
            if (isPrime(n)) {
                primeCount++;
            }
        }
        return primeCount;
    }

    public void collectNumbers(int depth, String number, char[] numbers, Set<Integer> found, boolean[] checked) {
        if (depth == numbers.length) {
            return;
        }

        for (int i = 0; i < numbers.length; i++) {
            if (!checked[i]) {
                checked[i] = true;
                String next = number + numbers[i];
                found.add(Integer.parseInt(next));
                collectNumbers(depth + 1, next, numbers, found, checked);
                checked[i] = false;
            }
        }
    }

    public boolean isPrime(int n) {
        if (n < 2) {
            return false;
        }
        for (int d = 2; d * d <= n; d++) {
            if (n % d == 0) {
                return false;
            }
        }
        return true;
    }
}
