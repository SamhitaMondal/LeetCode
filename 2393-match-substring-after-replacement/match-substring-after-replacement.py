class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:

        # Step 1: Store allowed replacements
        allowed = {}

        for ch in sub:
            allowed[ch] = {ch}

        for old, new in mappings:
            allowed.setdefault(old, {old}).add(new)

        # Step 2: Create bitmasks
        masks = {}

        for i, ch in enumerate(sub):
            for c in allowed[ch]:
                masks[c] = masks.get(c, 0) | (1 << i)

        # Step 3: Matching
        state = 0
        target = 1 << (len(sub) - 1)

        for ch in s:
            state = ((state << 1) | 1) & masks.get(ch, 0)

            if state & target:
                return True

        return False