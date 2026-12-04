# the user: a scripted answer to an ask; an unscripted ask fails loudly.
class Human:
    def __init__(self):
        self.__answers = {}

    def script(self, ask: str, answer: str) -> None:
        self.__answers[ask] = answer

    def answer(self, ask: str) -> str:
        if ask not in self.__answers:
            raise AssertionError(f"no scripted answer for {ask}")
        return self.__answers[ask]
