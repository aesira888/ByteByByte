
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        allowed = {}

        for old, new in mappings:
            if old not in allowed:
                allowed[old] = []

            allowed[old].append(new)

        for i in range(len(s) - len(sub) + 1):
            match = True

            for j in range(len(sub)):
                if s[i + j] != sub[j]:
                    if sub[j] not in allowed or s[i + j] not in allowed[sub[j]]:
                        match = False
                        break

            if match:
                return True

        return False
