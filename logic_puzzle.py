from escape_puzzle import EscapePuzzle


class LogicPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__("Logic Console", 15)

    def display_puzzle(self) -> None:
        print("===== LOGIC CONSOLE =====")
        print()
        print("A security code is multiplied by 3,")
        print("then increased by 12.")
        print("The result is 57.")
        print()
        print("What is the original security code?")

    def check_answer(self, user_answer: str) -> bool:
        if self.get_status() or self.is_locked_out():
            return False

        cleaned_input = str(user_answer).strip()

        try:
            parsed_number = int(cleaned_input)
        except ValueError:
            self.record_attempt()
            return False

        if self.is_correct(str(parsed_number)):
            self.mark_solved()
            return True

        self.record_attempt()
        return False