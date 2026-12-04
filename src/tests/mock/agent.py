import importlib
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Call:
    endpoint: str
    args: dict = field(default_factory=dict)


@dataclass(frozen=True)
class Ask:
    ask: str


@dataclass(frozen=True)
class Text:
    content: str


def call(endpoint: str, **args) -> Call:
    return Call(endpoint, args)


def ask(q: str) -> Ask:
    return Ask(q)


def text(content: str) -> Text:
    return Text(content)


class Agent:
    def __init__(self, scenario):
        self.__scenario = scenario
        self.__responder = None
        self.__transcript: list[tuple] = []

    def serve(self, responder) -> None:
        self.__responder = responder

    # drive the scripted model to its text turn
    def run(self, prompt: str = "") -> None:
        if self.__responder is None:
            raise AssertionError("no scenario scripted")
        self.__transcript.append(("prompt", prompt))
        while True:
            turn = self.__responder(self.__transcript)
            if isinstance(turn, Text):
                self.__transcript.append((turn, None))
                return
            self.__transcript.append((turn, self.__execute(turn)))

    @property
    def transcript(self) -> list[tuple]:
        return list(self.__transcript)

    def __execute(self, turn) -> object:
        if isinstance(turn, Call):
            domain, _, name = turn.endpoint.partition(".")
            if not name:
                raise AssertionError(f"an endpoint without a domain: {turn.endpoint}")
            return getattr(importlib.import_module(domain), name)(**turn.args)
        if isinstance(turn, Ask):
            return self.__scenario.human.answer(turn.ask)
        raise AssertionError(f"an unexecutable turn: {turn}")
