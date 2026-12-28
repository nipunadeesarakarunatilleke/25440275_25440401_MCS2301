"""Interpreter for MiniLang (Task 4) - TO BE WRITTEN.

scope is 'static' or 'dynamic'. Raise RuntimeErrorML(message) for run-time
errors such as division by zero.

Integer division rounds toward zero, so (0 - 7) / 2 is -3. Python's // rounds
down (-7 // 2 is -4), so do not use it directly for negative operands.
A negative exponent in ^ is a run-time error.
"""
from dataclasses import dataclass

from .ast_nodes import (BinOp, Bool, If, Let, Node, Not, Num, Var, FunDef, Call, Neg)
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

def eval_binop(node: BinOp, env: dict, scope: str):
    if node.op == "and":
        return eval_bool(node.left, env, scope) and eval_bool(node.right, env, scope)
    if node.op == "or":
        return eval_bool(node.left, env, scope) or eval_bool(node.right, env, scope)

    a = eval_int(node.left, env, scope)
    b = eval_int(node.right, env, scope)
    if node.op == "+":
        return a + b
    if node.op == "-":
        return a - b
    if node.op == "*":
        return a * b
    if node.op == "/":
        return divide(a, b)
    if node.op == "%":
        return remainder(a, b)
    if node.op == "^":
        return power(a, b)
    if node.op == "<":
        return a < b
    if node.op == "==":
        return a == b
    raise ValueError(f"unknown operator: {node.op}")    

def eval_var(node: Var, env: dict):
    value = env[node.name]              
    if isinstance(value, Closure):      
        raise RuntimeErrorML(f"function '{node.name}' used as a value")
    return value

def eval_if(node: If, env: dict, scope: str):
    if eval_bool(node.cond, env, scope):
        return evaluate(node.then_branch, env, scope)
    return evaluate(node.else_branch, env, scope)

def eval_let(node: Let, env: dict, scope: str):
    value = evaluate(node.value, env, scope)
    return evaluate(node.body, {**env, node.name: value}, scope)

def eval_fun(node: FunDef, env: dict, scope: str):
    closure = Closure(node.param, node.body, env)
    return evaluate(node.rest, {**env, node.name: closure}, scope)

def eval_call(node: Call, env: dict, scope: str):
    closure = env[node.name]
    if not isinstance(closure, Closure):
        raise RuntimeErrorML(f"'{node.name}' is not a function")
    arg = eval_int(node.arg, env, scope)
    base = closure.env if scope == "static" else env
    try:
        return eval_int(closure.body, {**base, closure.param: arg}, scope)
    except RecursionError:
        raise RuntimeErrorML("too many nested calls") from None

def evaluate(node: Node, env: dict, scope: str):
    if isinstance(node, (Num, Bool)):
        return node.value
    if isinstance(node, Var):
        return eval_var(node, env)
    if isinstance(node, Neg):
        return -eval_int(node.expr, env, scope)
    if isinstance(node, Not):
        return not eval_bool(node.expr, env, scope)
    if isinstance(node, BinOp):
        return eval_binop(node, env, scope)
    if isinstance(node, If):
        return eval_if(node, env, scope)
    if isinstance(node, Let):
        return eval_let(node, env, scope)
    if isinstance(node, FunDef):
        return eval_fun(node, env, scope)
    if isinstance(node, Call):
        return eval_call(node, env, scope)
    raise TypeError(f"unknown node: {node!r}")


def format_value(value) -> str:
    """Print values as required: 7, true or false."""
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)
