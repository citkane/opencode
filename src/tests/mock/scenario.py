import shutil
import tempfile
from pathlib import Path

from data import db
from tests.mock.agent import Agent
from tests.mock.human import Human


# the case's world: a repo root at the production layout, a real state, and its
# actors; data.db.ROOT is bound to it for the case and restored on exit.
class Scenario:
    def __init__(self, root: Path | None = None):
        self.__root = root or Path(tempfile.mkdtemp(prefix="scenario_"))
        self.__temp = root is None
        self.__saved = None
        self.__human = Human()
        self.__agent = Agent(self)

    @property
    def root(self) -> Path:
        return self.__root

    @property
    def human(self) -> Human:
        return self.__human

    @property
    def agent(self) -> Agent:
        return self.__agent

    # a connection to the case's state: the production open_db, the production layout
    def db(self):
        return db.open_db()

    def __enter__(self):
        self.__root.mkdir(parents=True, exist_ok=True)
        self.__saved = db.ROOT
        db.ROOT = self.__root
        return self

    def __exit__(self, *exc):
        db.ROOT = self.__saved
        if self.__temp:
            shutil.rmtree(self.__root, ignore_errors=True)
