from typing import List, Tuple, Callable


def input_error(func: Callable[..., str]) -> Callable[..., str]:
    """
    Decorator for handling user input errors.

    Catches IndexError, ValueError and KeyError and returns
    user-friendly messages instead of stopping the program.
    """

    def inner(*args, **kwargs) -> str:
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Give me name and valid phone number please."
        except IndexError:
            return "Enter the argument for the command."
        except KeyError:
            return "Enter user name."

    return inner


def parse_input(user_input: str) -> Tuple[str, List[str]]:
    """
    Parse user input into command and arguments.

    Splits the input string by spaces.
    Returns command in lowercase and list of arguments.

    Example:
        "add John 123" → ("add", ["John", "123"])
    """
    parts: List[str] = user_input.strip().split()
    if not parts:
        return "", []

    command: str = parts[0].lower()
    args: List[str] = parts[1:]
    return command, args
