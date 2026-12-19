from escape_puzzle import EscapePuzzle
from cipher_puzzle import CipherPuzzle
from logic_puzzle import LogicPuzzle

# 1. EscapePuzzle cannot be instantiated directly
try:
    EscapePuzzle("Test", "1")
    assert False, "EscapePuzzle should be abstract"
except TypeError:
    pass

# 2. CipherPuzzle checks
c = CipherPuzzle()
assert c.check_answer("  pisay  ") is True
assert c.get_status() is True

# 3. LogicPuzzle checks (invalid, wrong, valid, lock-out)
l = LogicPuzzle()
assert l.check_answer("hello") is False
assert l.check_answer("12") is False
assert l.check_answer(" 15 ") is True
assert l.get_status() is True

l2 = LogicPuzzle()
for _ in range(3):
    l2.check_answer("wrong")
assert l2.is_locked_out() is True
assert l2.check_answer("15") is False

print("All Developer A class checks passed.")