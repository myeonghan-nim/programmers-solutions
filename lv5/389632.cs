using System.Collections.Generic;

public class Solution {
    private string s;
    private List<int>[] positions;  // 알파벳별 등장 위치(1부터)
    private int[] indexInLetter;  // x번 문자가 positions[s[x-1]]의 몇 번째인지
    // 알파벳 c의 구간 i는 positions[c]의 [starts[c][i], starts[c][i+1]) 범위이고 labels[c][i] 노드에 속한다
    private List<int>[] starts;
    private List<int>[] labels;
    // 노드마다 유니온 파인드 부모와, 루트일 때 속한 문자열 번호를 둔다
    private List<int> parent;
    private List<int> owner;

    public string[] solution(string s, string[] query) {
        // 알파벳마다 "그 알파벳이 나오는 위치들"을 구간으로 나눠 각 구간에 노드 번호를 붙인다. 문자열 하나는 알파벳별로 노드 하나씩만 가지며, 합치기는 같은 알파벳 노드끼리 유니온 파인드로 묶는다.
        // 시간 복잡도: O(n + 26q(n + q)) (n은 s의 길이, q는 쿼리 수. 구간 목록의 Insert·RemoveRange와 5번 쿼리가 쿼리마다 구간과 문자열 수에 비례한다)
        this.s = s;
        positions = new List<int>[26];
        indexInLetter = new int[s.Length + 1];
        starts = new List<int>[26];
        labels = new List<int>[26];
        parent = new List<int>();
        owner = new List<int>();
        for (int c = 0; c < 26; c++) {
            positions[c] = new List<int>();
        }
        for (int x = 1; x <= s.Length; x++) {
            List<int> letterPositions = positions[s[x - 1] - 'a'];
            indexInLetter[x] = letterPositions.Count;
            letterPositions.Add(x);
        }

        // lettersOf[문자열 번호][알파벳] = 노드(없으면 -1), 합쳐져 사라진 문자열은 null
        var lettersOf = new List<int[]> { NoLetters() };
        for (int c = 0; c < 26; c++) {
            if (positions[c].Count > 0) {
                lettersOf[0][c] = NewNode(0);
                starts[c] = new List<int> { 0 };
                labels[c] = new List<int> { lettersOf[0][c] };
            }
        }

        var result = new List<string>();
        foreach (string line in query) {
            string[] args = line.Split(' ');

            if (args[0] == "1") {
                bool same = StringOf(int.Parse(args[1])) == StringOf(int.Parse(args[2]));
                result.Add(same ? "YES" : "NO");
            } else if (args[0] == "2") {
                int[] source = lettersOf[StringOf(int.Parse(args[1]))];
                int newId = lettersOf.Count;
                int[] moved = NoLetters();
                foreach (char letter in args[2]) {
                    int c = letter - 'a';
                    if (source[c] < 0) {
                        continue;  // 문자열에 없는 알파벳이거나 word에 두 번째로 나온 알파벳
                    }
                    moved[c] = source[c];
                    source[c] = -1;
                    owner[Find(moved[c])] = newId;
                }
                lettersOf.Add(moved);
            } else if (args[0] == "3") {
                int x = int.Parse(args[1]), y = int.Parse(args[2]);
                int newId = lettersOf.Count;
                int[] moved = NoLetters();
                foreach (char letter in args[3]) {
                    int c = letter - 'a';
                    if (moved[c] >= 0) {
                        continue;
                    }
                    List<int> letterPositions = positions[c];
                    int lo = LowerBound(letterPositions, x, 0), hi = LowerBound(letterPositions, y + 1, 0);
                    if (lo == hi) {
                        continue;
                    }
                    List<int> letterStarts = starts[c], letterLabels = labels[c];
                    // lo와 hi에서 구간이 시작하도록 쪼갠 뒤, 그 사이 구간들을 새 노드 하나로 덮는다
                    int a = LowerBound(letterStarts, lo + 1, 0) - 1;
                    if (letterStarts[a] != lo) {
                        a++;
                        letterStarts.Insert(a, lo);
                        letterLabels.Insert(a, letterLabels[a - 1]);
                    }
                    int b = LowerBound(letterStarts, hi, a);
                    if (hi < letterPositions.Count && (b == letterStarts.Count || letterStarts[b] != hi)) {
                        letterStarts.Insert(b, hi);
                        letterLabels.Insert(b, letterLabels[b - 1]);
                    }
                    moved[c] = NewNode(newId);
                    letterLabels[a] = moved[c];
                    letterStarts.RemoveRange(a + 1, b - a - 1);
                    letterLabels.RemoveRange(a + 1, b - a - 1);
                }
                lettersOf.Add(moved);
            } else if (args[0] == "4") {
                int first = StringOf(int.Parse(args[1])), second = StringOf(int.Parse(args[2]));
                if (first == second) {
                    continue;
                }
                if (first > second) {
                    int temp = first;
                    first = second;
                    second = temp;
                }
                int[] kept = lettersOf[first];
                for (int c = 0; c < 26; c++) {
                    int node = lettersOf[second][c];
                    if (node < 0) {
                        continue;
                    }
                    if (kept[c] >= 0) {
                        parent[Find(node)] = Find(kept[c]);
                    } else {
                        kept[c] = node;
                        owner[Find(node)] = first;
                    }
                }
                lettersOf[second] = null;
            } else {
                // 문자 수는 남아 있는 구간 길이를 루트 노드별로 더해 한 번에 센다
                int[] count = new int[parent.Count];
                for (int c = 0; c < 26; c++) {
                    for (int k = 0; starts[c] != null && k < starts[c].Count; k++) {
                        int end = k + 1 < starts[c].Count ? starts[c][k + 1] : positions[c].Count;
                        count[Find(labels[c][k])] += end - starts[c][k];
                    }
                }
                foreach (int[] letters in lettersOf) {
                    if (letters == null) {
                        continue;
                    }
                    var composition = new List<string>();
                    for (int c = 0; c < 26; c++) {
                        if (letters[c] >= 0 && count[Find(letters[c])] > 0) {
                            composition.Add((char)('a' + c) + " " + count[Find(letters[c])]);
                        }
                    }
                    if (composition.Count > 0) {
                        result.Add(string.Join(" ", composition));
                    }
                }
            }
        }
        return result.ToArray();
    }

    private static int[] NoLetters() {
        int[] letters = new int[26];
        for (int c = 0; c < 26; c++) {
            letters[c] = -1;
        }
        return letters;
    }

    private int NewNode(int stringId) {
        parent.Add(parent.Count);
        owner.Add(stringId);
        return parent.Count - 1;
    }

    private int Find(int node) {
        int root = node;
        while (parent[root] != root) {
            root = parent[root];
        }
        while (parent[node] != root) {
            int next = parent[node];
            parent[node] = root;
            node = next;
        }
        return root;
    }

    private int StringOf(int x) {
        int c = s[x - 1] - 'a';
        int j = LowerBound(starts[c], indexInLetter[x] + 1, 0) - 1;
        return owner[Find(labels[c][j])];
    }

    // list[from..]에서 value 이상인 첫 위치
    private static int LowerBound(List<int> list, int value, int from) {
        int lo = from, hi = list.Count;
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (list[mid] < value) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        return lo;
    }
}
