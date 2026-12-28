class Solution:
    def isValid(self, s: str) -> bool:
        valid_pairs = {'{': '}', '(': ')', "[": "]"}
        tracker = {}

        for i in range(len(s)):
            tracker[s[i]] = i

        for symbol, index in tracker.items():
            print(symbol)
            if symbol not in valid_pairs.keys():
                continue
            symbol_pair = valid_pairs[symbol]
            pair_index = tracker[symbol_pair]

            if (pair_index - index - 1) % 2 != 0: 
                return False
            
        
        return True