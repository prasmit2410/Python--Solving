class Solution:
    def isNumber(self, s: str) -> bool:
        # State transitions: each dictionary maps a character group to the next state
        dfa = [
            {"digit": 1, "sign": 2, "dot": 3},              # 0: Start
            {"digit": 1, "dot": 4, "exp": 5},               # 1: Integer digits
            {"digit": 1, "dot": 3},                         # 2: Initial sign (+/-)
            {"digit": 4},                                   # 3: Leading dot without digits yet (e.g., "-.9")
            {"digit": 4, "exp": 5},                         # 4: Decimal with at least one digit (e.g., "4.", "3.14")
            {"sign": 6, "digit": 7},                        # 5: Exponent ('e'/'E')
            {"digit": 7},                                   # 6: Exponent sign (e.g., "3e+7")
            {"digit": 7},                                   # 7: Exponent integer digits
        ]
        valid_final_states = {1, 4, 7}
        state = 0

        for char in s:
            if char.isdigit():
                group = "digit"
            elif char in "+-":
                group = "sign"
            elif char == ".":
                group = "dot"
            elif char in "eE":
                group = "exp"
            else:
                return False

            if group not in dfa[state]:
                return False
            state = dfa[state][group]

        return state in valid_final_states
