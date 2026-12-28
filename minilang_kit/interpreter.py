"""Interpreter for MiniLang (Task 4) - TO BE WRITTEN.

scope is 'static' or 'dynamic'. Raise RuntimeErrorML(message) for run-time
errors such as division by zero.

Integer division rounds toward zero, so (0 - 7) / 2 is -3. Python's // rounds
down (-7 // 2 is -4), so do not use it directly for negative operands.
A negative exponent in ^ is a run-time error.
"""
from dataclasses import dataclass

from .ast_nodes import (Node)
from .errors import RuntimeErrorML

@dataclass
class Closure:
    param: str
    body: Node
    env: dict

def eval_int(node: Node, env: dict, scope: str) -> int:
    value = evaluate(node, env, scope)
    if isinstance(value, bool):         
        raise RuntimeErrorML("expected an integer, found a boolean")
    return value

def eval_bool(node: Node, env: dict, scope: str) -> bool:
    value = evaluate(node, env, scope)
    if not isinstance(value, bool):
        raise RuntimeErrorML("expected a boolean, found an integer")
    return value

def divide(a: int, b: int) -> int:
    if b == 0:
        raise RuntimeErrorML("division by zero")
    quotient = abs(a) // abs(b)
    return quotient if (a < 0) == (b < 0) else -quotient

def remainder(a: int, b: int) -> int:
    if b == 0:
        raise RuntimeErrorML("modulo by zero")
    return a - b * divide(a, b)

def power(a: int, b: int) -> int:
    if b < 0:
        raise RuntimeErrorML("negative exponent")
    return a ** b

def evaluate(node: Node, env: dict, scope: str):
    # TODO: one case per node type. Under static scoping a function value
    # must remember its defining environment (a closure); under dynamic
    # scoping the body is evaluated in the environment at the call.
    raise NotImplementedError("interpreter not implemented yet")


def format_value(value) -> str:
    """Print values as required: 7, true or false."""
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)
