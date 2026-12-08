from escape_puzzle import EscapePuzzle


class CipherPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__("Cipher Terminal", "PISAY")

    def display_puzzle(self) -> None:
        print("===== CIPHER TERMINAL =====")
        print()
        print("Decode the encrypted message:")
        print("QJTBZ")
        print()
        print("Hint: Move each letter one position \n" \
        "backward in the alphabet.")

    def check_answer(self, user_answer: str) -> bool:
        if self.get_status() or self.is_locked_out():
            return False

        cleaned_answer = str(user_answer).strip().upper()

        if self.is_correct(cleaned_answer):
            self.mark_solved()
            return True

        self.record_attempt()
        return False