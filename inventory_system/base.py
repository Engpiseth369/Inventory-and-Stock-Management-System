from abc import ABC, abstractmethod


class BaseEntity(ABC):
    def __init__(self, entity_id):
        self._id = entity_id

    @property
    def id(self):
        return self._id

    @abstractmethod
    def to_row(self):
        pass

    @abstractmethod
    def get_info(self):
        pass
