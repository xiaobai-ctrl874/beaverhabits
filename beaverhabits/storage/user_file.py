import asyncio
import json
import os
import tempfile
from pathlib import Path
from typing import Optional

from fastapi_users_db_sqlalchemy import UUID_ID
from nicegui import background_tasks, core, observables

from beaverhabits.app.db import User
from beaverhabits.configs import USER_DATA_FOLDER
from beaverhabits.logger import logger
from beaverhabits.storage.dict import DictHabitList
from beaverhabits.storage.storage import HabitListNotFoundError, UserStorage

KEY_NAME = "data"


def _atomic_write_text(filepath: Path, content: str, encoding: str) -> None:
    filepath.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(
        prefix=f".{filepath.name}.", suffix=".tmp", dir=filepath.parent
    )
    try:
        with os.fdopen(fd, "w", encoding=encoding) as stream:
            stream.write(content)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, filepath)
    finally:
        Path(temporary).unlink(missing_ok=True)


def write_json_snapshot(filepath: Path, content: str, encoding: str = "utf-8") -> None:
    """Replace a complete JSON file atomically, retaining its last valid version."""
    json.loads(content)
    if filepath.exists():
        try:
            previous = filepath.read_text(encoding=encoding)
            json.loads(previous)
        except (ValueError, OSError):
            logger.warning(f"Keeping existing recovery backup for {filepath}")
        else:
            _atomic_write_text(
                filepath.with_suffix(filepath.suffix + ".bak"), previous, encoding
            )
    _atomic_write_text(filepath, content, encoding)


class FilePersistentDict(observables.ObservableDict):

    def __init__(
        self, filepath: Path, encoding: Optional[str] = None, *, indent: bool = False
    ) -> None:
        self.filepath = filepath
        self.encoding = encoding
        self.indent = indent
        self._deleted = False
        self._io_lock = asyncio.Lock()
        try:
            backup = filepath.with_suffix(filepath.suffix + ".bak")
            if not filepath.exists() and backup.exists():
                data = json.loads(backup.read_text(encoding))
                logger.warning(f"Recovered missing storage from {backup}")
            else:
                data = (
                    json.loads(filepath.read_text(encoding))
                    if filepath.exists()
                    else {}
                )
        except Exception as e:
            try:
                data = json.loads(backup.read_text(encoding))
                logger.warning(f"Recovered damaged storage from {backup}")
            except Exception:
                raise ValueError(f"Could not load storage file {filepath}", e) from e
        super().__init__(data, on_change=self.backup)
        core.app.on_shutdown(self.flush)

    async def flush(self) -> None:
        """Persist the newest in-memory state, including during graceful shutdown."""
        async with self._io_lock:
            if self._deleted or not self:
                return
            content = json.dumps(self, indent=self.indent, ensure_ascii=False)
            await asyncio.to_thread(
                write_json_snapshot, self.filepath, content, self.encoding or "utf-8"
            )

    def backup(self) -> None:
        """Back up the data to the given file path."""
        if self._deleted:
            return

        if not self.filepath.exists():
            if not self:
                return
            self.filepath.parent.mkdir(exist_ok=True)

        async def backup() -> None:
            await self.flush()

        if core.is_loop_running():
            background_tasks.create_lazy(backup(), name=self.filepath.stem)
        else:
            core.app.on_startup(backup)

    async def delete(self) -> None:
        """Stop future backups and permanently remove the backing file."""
        self._deleted = True
        async with self._io_lock:
            self.filepath.unlink(missing_ok=True)
            self.filepath.with_suffix(self.filepath.suffix + ".bak").unlink(
                missing_ok=True
            )


class UserDiskStorage(UserStorage[DictHabitList]):
    def __init__(self):
        self.user: dict[UUID_ID, FilePersistentDict] = {}

    def _get_persistent_dict(self, user: User) -> FilePersistentDict:
        if user.id in self.user:
            return self.user[user.id]

        path = self._path_for(user)
        d = FilePersistentDict(path, encoding="utf-8")

        # Cache the persistent dict
        self.user[user.id] = d

        return d

    @staticmethod
    def _path_for(user: User) -> Path:
        return Path(USER_DATA_FOLDER) / f"{user.email}.json"

    async def get_user_habit_list(self, user: User) -> DictHabitList:
        d = self._get_persistent_dict(user).get(KEY_NAME)
        if not d:
            raise HabitListNotFoundError(
                f"User {user.email} does not have a habit list, cannot load it."
            )
        habit_list = DictHabitList(d)
        habit_list.sync_user_id = str(user.id)
        return habit_list

    async def init_user_habit_list(self, user: User, habit_list: DictHabitList) -> None:
        d = self._get_persistent_dict(user)
        if d.get(KEY_NAME):
            raise Exception(
                f"User {user.email} already has a habit list, cannot save it."
            )

        d[KEY_NAME] = habit_list.data

    async def delete_user_habit_list(self, user: User) -> None:
        persistent_dict = self.user.pop(user.id, None)
        if persistent_dict is not None:
            await persistent_dict.delete()
            return

        path = self._path_for(user)
        path.unlink(missing_ok=True)
        path.with_suffix(path.suffix + ".bak").unlink(missing_ok=True)
