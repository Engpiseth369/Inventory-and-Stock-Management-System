class InventoryError(Exception):
    pass


class NotFoundError(InventoryError):
    pass


class InsufficientStockError(InventoryError):
    pass


class InvalidInputError(InventoryError):
    pass
