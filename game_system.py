from cipher_puzzle import CipherPuzzle
from logic_puzzle import LogicPuzzle
from code_vault import CodeVault

# ---------- puzzle objects ----------
cipher_terminal = CipherPuzzle()
logic_console = LogicPuzzle()
final_vault = CodeVault()

escape_puzzles = [cipher_terminal, logic_console, final_vault]


def show_escape_success():
    print("\n====================================")
    print("        ESCAPE SUCCESSFUL!")
    print("  You have unlocked the laboratory!")
    print("====================================")


def show_security_lock_warning(puzzle):
    print(f"\n*** SECURITY WARNING: {puzzle.puzzle_name} is permanently locked! ***")
    print("*** No more attempts are allowed for this game. ***")


# ---------- polymorphic function ----------
def run_puzzle(puzzle):
    """Works for ANY EscapePuzzle object (polymorphism)."""
    puzzle.display_puzzle()
    user_answer = input("\nEnter your answer: ")
    result = puzzle.check_answer(user_answer)

    if result:
        print(f"\nCorrect! {puzzle.puzzle_name} has been unlocked!")
    else:
        print("\nIncorrect answer!")
        attempts = puzzle.get_attempts()
        remaining = 3 - attempts
        print(f"Incorrect attempts: {attempts}")
        print(f"Remaining attempts: {remaining}")
        if puzzle.is_locked_out():
            show_security_lock_warning(puzzle)

    return result


def get_current_puzzle():
    """First unsolved puzzle, or None if all are solved."""
    for puzzle in escape_puzzles:
        if not puzzle.get_status():
            return puzzle
    return None


def view_progress():
    print("\n===== PUZZLE PROGRESS =====")
    current = get_current_puzzle()

    for number, puzzle in enumerate(escape_puzzles, start=1):
        if puzzle.get_status():
            status = "SOLVED"
        elif puzzle is current:
            status = "SECURITY LOCKED" if puzzle.is_locked_out() else "AVAILABLE"
        else:
            status = "LOCKED"
        print(f"{number}. {puzzle.puzzle_name} - {status}")


def view_attempts():
    print("\n===== INCORRECT ATTEMPTS =====")
    total = 0

    for puzzle in escape_puzzles:
        attempts = puzzle.get_attempts()
        print(f"{puzzle.puzzle_name}: {attempts}")
        total += attempts

    print("----------------------------")
    print(f"Total Incorrect Attempts: {total}")


def solve_current_puzzle():
    current = get_current_puzzle()

    if current is None:
        show_escape_success()
        return

    if current.is_locked_out():
        show_security_lock_warning(current)
        return

    if run_puzzle(current):
        if get_current_puzzle() is not None:
            print("The next puzzle is now available!")
        else:
            show_escape_success()
    # if incorrect, simply return to the menu
