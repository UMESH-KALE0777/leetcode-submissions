from functools import cache
from typing import List, Tuple, Union

Token = Union[str, Tuple[int, ...]]

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        def tokenize(s: str) -> List[Token]:
            tokens: List[Token] = []
            i, n = 0, len(s)
            while i < n:
                if s[i].isdigit():
                    j = i
                    while j < n and s[j].isdigit():
                        j += 1
                    d = s[i:j]
                    k = j - i
                    if k == 1:
                        tokens.append((int(d),))
                    elif k == 2:
                        tokens.append(tuple(sorted({int(d), int(d[0]) + int(d[1])})))
                    else:  # k == 3 (at most 3 consecutive digits by constraint)
                        tokens.append(tuple(sorted({
                            int(d),
                            int(d[0]) + int(d[1:]),
                            int(d[:2]) + int(d[2]),
                            int(d[0]) + int(d[1]) + int(d[2]),
                        })))
                    i = j
                else:
                    tokens.append(s[i])
                    i += 1
            return tokens

        def build_bounds(tokens: List[Token]) -> Tuple[List[int], List[int]]:
            m = len(tokens)
            min_rem = [0] * (m + 1)
            max_rem = [0] * (m + 1)
            for idx in range(m - 1, -1, -1):
                tok = tokens[idx]
                if isinstance(tok, str):
                    min_rem[idx] = min_rem[idx + 1] + 1
                    max_rem[idx] = max_rem[idx + 1] + 1
                else:
                    min_rem[idx] = min_rem[idx + 1] + tok[0]
                    max_rem[idx] = max_rem[idx + 1] + tok[-1]
            return min_rem, max_rem

        t1, t2 = tokenize(s1), tokenize(s2)
        m1, m2 = len(t1), len(t2)
        min1, max1 = build_bounds(t1)
        min2, max2 = build_bounds(t2)

        @cache
        def dfs(i: int, j: int, diff: int) -> bool:
            if i == m1 and j == m2:
                return diff == 0

            # Prune impossible offsets: total lengths match iff diff == L2 - L1
            if not (min2[j] - max1[i] <= diff <= max2[j] - min1[i]):
                return False

            if diff == 0:
                if isinstance(t1[i], str) and isinstance(t2[j], str):
                    return t1[i] == t2[j] and dfs(i + 1, j + 1, 0)
                if not isinstance(t1[i], str):
                    return any(dfs(i + 1, j, length) for length in t1[i])
                return any(dfs(i, j + 1, -length) for length in t2[j])

            if diff > 0:
                # s1 is ahead by diff wildcards; advance s2
                if isinstance(t2[j], str):
                    return dfs(i, j + 1, diff - 1)
                return any(dfs(i, j + 1, diff - length) for length in t2[j])

            # diff < 0: s2 is ahead by -diff wildcards; advance s1
            if isinstance(t1[i], str):
                return dfs(i + 1, j, diff + 1)
            return any(dfs(i + 1, j, diff + length) for length in t1[i])

        return dfs(0, 0, 0)