"""Type checker for MiniLang (Task 3) - TO BE WRITTEN.

Follow your attribute grammar: the environment `env` is the inherited
attribute (variable name -> type) and the returned type is the synthesised
attribute. Raise TypeCheckError(message) for type errors.
"""
from .ast_nodes import (Node, Num, Bool, Var, BinOp, Not, Neg, Let, If, FunDef, Call)
from .errors import TypeCheckError

INT, BOOL, FUN = "int", "bool", "int -> int"

def expect_type(node: Node, env: dict[str, str], wanted: str, where: str) -> None:
    actual = type_of(node, env)
    if actual != wanted:
        raise TypeCheckError(f"{where} must be {wanted}, found {actual}")

def type_var(node: Var, env: dict[str, str]) -> str:
    if node.name not in env:
        raise TypeCheckError(f"undeclared variable '{node.name}'")
    if env[node.name] == FUN:
        raise TypeCheckError(f"function '{node.name}' used as a value")
    return env[node.name]

def type_of(node: Node, env: dict[str, str]) -> str:
    # TODO: one case per node type
    raise NotImplementedError("type checker not implemented yet")


def check(node: Node) -> str:
    return type_of(node, {})
