# what was successfully actioned.
def success(what: str, action: str) -> str:
    return f"{what} was successfully {action}"

# what was not found; an empty ref omits the slot.
def not_found(what: str, ref: str = "") -> str:
    target = f"{what} {ref}" if ref else what
    return f"{target} was not found"

# what returned an error — message.
def error(what: str, message: str) -> str:
    return f"{what} returned an error: {message}"
