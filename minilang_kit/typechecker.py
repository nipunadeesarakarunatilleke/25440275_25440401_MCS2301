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

def type_binop(node: BinOp, env: dict[str, str]) -> str:
    if node.op in ("and", "or"):
        operand, result = BOOL, BOOL
    elif node.op in ("<", "=="):
        operand, result = INT, BOOL
    else:                               # + - * / % ^
        operand, result = INT, INT
    expect_type(node.left, env, operand, f"left operand of '{node.op}'")
    expect_type(node.right, env, operand, f"right operand of '{node.op}'")
    return result

def type_if(node: If, env: dict[str, str]) -> str:
    expect_type(node.cond, env, BOOL, "condition of 'if'")
    then_type = type_of(node.then_branch, env)
    else_type = type_of(node.else_branch, env)
    if then_type != else_type:
        raise TypeCheckError("branches of 'if' have different types: "
                             f"{then_type} and {else_type}")
    return then_type

def type_let(node: Let, env: dict[str, str]) -> str:
    value_type = type_of(node.value, env)
    return type_of(node.body, {**env, node.name: value_type})

def type_fun(node: FunDef, env: dict[str, str]) -> str:
    expect_type(node.body, {**env, node.param: INT}, INT,
                f"body of function '{node.name}'")
    return type_of(node.rest, {**env, node.name: FUN})

def type_call(node: Call, env: dict[str, str]) -> str:
    if node.name not in env:
        raise TypeCheckError(f"undeclared function '{node.name}'")
    if env[node.name] != FUN:
        raise TypeCheckError(f"'{node.name}' is not a function")
    expect_type(node.arg, env, INT, f"argument of '{node.name}'")
    return INT

def check(node: Node) -> str:
    return type_of(node, {})
