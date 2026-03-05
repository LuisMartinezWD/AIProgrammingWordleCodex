from __future__ import annotations

from enum import Enum, auto
from typing import List


class RoundState(Enum):
    WORD_ENTRY = auto()
    CONFIRM = auto()
    SCORE = auto()
    IS_WINNER = auto()
    REVIEW = auto()
    CONFIRM_AFTER_REVIEW = auto()
    DISPLAY = auto()


class Wordle:
    MAX_ATTEMPTS = 6

    def __init__(self, secret_word: str):
        self.secret_word = secret_word.lower()
        self.attempt_count = 0
        self.has_won = False
        self.attempts: List[str] = []
        self._current_guess = ""

    def Score(self) -> None:
        """Updates attempt count and records current guess."""
        self.attempt_count += 1
        self.attempts.append(self._current_guess)

    def IsWinner(self) -> bool:
        """Checks if current guess matches secret word."""
        self.has_won = self._current_guess == self.secret_word
        return self.has_won

    def _build_review(self, guess: str) -> tuple[list[str], list[tuple[int, str]]]:
        present_letters = sorted({ch for ch in guess if ch in self.secret_word})
        correct_positions = [
            (index + 1, letter)
            for index, letter in enumerate(guess)
            if index < len(self.secret_word) and self.secret_word[index] == letter
        ]
        return present_letters, correct_positions

    def Display(self) -> None:
        print("\n=== Round Summary ===")
        print(f"Attempt count: {self.attempt_count}")
        print("Attempts:")
        if self.attempts:
            for idx, attempt in enumerate(self.attempts, start=1):
                print(f"  {idx}. {attempt}")
        else:
            print("  (none)")

        if self.has_won:
            print("You Won.")
        else:
            print("You Lost.")

        input("Press Enter to return to the main menu...")

    def PlayRound(self) -> None:
        state = RoundState.WORD_ENTRY

        while True:
            if state == RoundState.WORD_ENTRY:
                guess = input("Enter a 5-letter word: ").strip().lower()
                if len(guess) != 5 or not guess.isalpha():
                    print("Invalid guess. Please enter exactly five letters.")
                    continue
                self._current_guess = guess
                state = RoundState.CONFIRM

            elif state == RoundState.CONFIRM:
                confirm = input(f"Use '{self._current_guess}'? (y/n): ").strip().lower()
                if confirm in {"y", "yes"}:
                    state = RoundState.SCORE
                elif confirm in {"n", "no"}:
                    state = RoundState.WORD_ENTRY
                else:
                    print("Please answer y or n.")

            elif state == RoundState.SCORE:
                self.Score()
                state = RoundState.IS_WINNER

            elif state == RoundState.IS_WINNER:
                if self.IsWinner():
                    state = RoundState.DISPLAY
                elif self.attempt_count >= self.MAX_ATTEMPTS:
                    state = RoundState.DISPLAY
                else:
                    state = RoundState.REVIEW

            elif state == RoundState.REVIEW:
                present_letters, correct_positions = self._build_review(self._current_guess)

                if present_letters:
                    print("Letters present in secret word:", ", ".join(present_letters))
                else:
                    print("Letters present in secret word: none")

                if correct_positions:
                    formatted = ", ".join(f"pos {pos}:{letter}" for pos, letter in correct_positions)
                    print("Correct position letters:", formatted)
                else:
                    print("Correct position letters: none")

                state = RoundState.CONFIRM_AFTER_REVIEW

            elif state == RoundState.CONFIRM_AFTER_REVIEW:
                input("Press Enter to continue to next guess...")
                state = RoundState.WORD_ENTRY

            elif state == RoundState.DISPLAY:
                self.Display()
                return


def main() -> None:
    while True:
        print("\n=== Wordle Menu ===")
        print("1. Play a round of Wordle")
        print("2. Leave")
        choice = input("Select an option: ").strip()

        if choice == "1":
            game = Wordle(secret_word="crane")
            game.PlayRound()
        elif choice == "2":
            print("Thanks for Playing and come back another time!")
            break
        else:
            print("Invalid option. Please choose 1 or 2.")


if __name__ == "__main__":
    main()
