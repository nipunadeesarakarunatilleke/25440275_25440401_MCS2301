"""Recursive-descent parser for MiniLang (Task 2) - TO BE WRITTEN.

The helper methods below handle the token stream and produce parse errors
in the required format. Write one parse_... method per nonterminal of your
grammar (grammar.ebnf), and rewrite left-recursive rules as loops
(left-associative) or right recursion (right-associative).
"""
from .ast_nodes import (Node, Num, Bool, Var, BinOp, Not, Neg, Let, If, FunDef, Call)
from .errors import ParseError
from .lexer import Token, tokenize


class Parser:
    def __init__(self, tokens: list[Token]):
        self.tokens = tokens
        self.pos = 0

    # ---- helpers ----

    def peek(self) -> Token:
        return self.tokens[self.pos]

    def advance(self) -> Token:
        tok = self.tokens[self.pos]
        if tok.kind != "EOF":
            self.pos += 1
        return tok

    def check(self, kind: str, value: str | None = None) -> bool:
        tok = self.peek()
        return tok.kind == kind and (value is None or tok.value == value)

    def match(self, kind: str, value: str | None = None) -> bool:
        """Consume the next token if it matches; return whether it did."""
        if self.check(kind, value):
            self.advance()
            return True
        return False

    def expect(self, kind: str, value: str | None = None) -> Token:
        """Consume the next token, or raise a parse error at its position."""
        if self.check(kind, value):
            return self.advance()
        tok = self.peek()
        wanted = value if value is not None else kind.lower()
        raise ParseError(tok.line, tok.col, wanted)

    # ---- grammar ----

    def parse_program(self) -> Node:
        node = self.parse_expr()
        self.expect("EOF")          # the whole input must be one expression
        return node

    def parse_expr(self) -> Node:
        if self.match("KEYWORD", "let"):
            if self.match("KEYWORD", "fun"):
                return self.parse_fun()
            return self.parse_let()
        if self.match("KEYWORD", "if"):
            return self.parse_if()
        return self.parse_or()

    def parse_let(self) -> Node:
        # "let" IDENT "=" Expr "in" Expr ("let" is already consumed)
        name = self.expect("IDENT").value
        self.expect("OP", "=")
        value = self.parse_expr()
        self.expect("KEYWORD", "in")
        body = self.parse_expr()
        return Let(name, value, body)

    def parse_fun(self) -> Node:
        # "let" "fun" IDENT "(" IDENT ")" "=" Expr "in" Expr
        # ("let" and "fun" are already consumed)
        name = self.expect("IDENT").value
        self.expect("OP", "(")
        param = self.expect("IDENT").value
        self.expect("OP", ")")
        self.expect("OP", "=")
        body = self.parse_expr()
        self.expect("KEYWORD", "in")
        rest = self.parse_expr()
        return FunDef(name, param, body, rest)

    def parse_if(self) -> Node:
        # "if" Expr "then" Expr "else" Expr ("if" is already consumed)
        cond = self.parse_expr()
        self.expect("KEYWORD", "then")
        then_branch = self.parse_expr()
        self.expect("KEYWORD", "else")
        else_branch = self.parse_expr()
        return If(cond, then_branch, else_branch)

    def parse_or(self) -> Node:
        # Or = Or "or" And | And, as a loop
        left = self.parse_and()
        while self.match("KEYWORD", "or"):
            right = self.parse_and()
            left = BinOp("or", left, right)
        return left

    def parse_and(self) -> Node:
        # And = And "and" Not | Not, as a loop
        left = self.parse_not()
        while self.match("KEYWORD", "and"):
            right = self.parse_not()
            left = BinOp("and", left, right)
        return left

    def parse_not(self) -> Node:
        # Not = "not" Not | Compare
        if self.match("KEYWORD", "not"):
            return Not(self.parse_not())
        return self.parse_compare()

    def parse_compare(self) -> Node:
        # Compare = Sum ( "<" | "==" ) Sum | Sum (cannot be chained)
        left = self.parse_sum()
        if self.check("OP", "<") or self.check("OP", "=="):
            op = self.advance().value
            right = self.parse_sum()
            return BinOp(op, left, right)
        return left

    def parse_sum(self) -> Node:
        # Sum = Sum ( "+" | "-" ) Term | Term, as a loop
        left = self.parse_term()
        while self.check("OP", "+") or self.check("OP", "-"):
            op = self.advance().value
            right = self.parse_term()
            left = BinOp(op, left, right)
        return left

    def parse_term(self) -> Node:
        # Term = Term ( "*" | "/" | "%" ) Unary | Unary, as a loop
        left = self.parse_unary()
        while self.check("OP", "*") or self.check("OP", "/") or self.check("OP", "%"):
            op = self.advance().value
            right = self.parse_unary()
            left = BinOp(op, left, right)
        return left

    def parse_unary(self) -> Node:
        # Unary = "-" Unary | Power
        if self.match("OP", "-"):
            return Neg(self.parse_unary())
        return self.parse_power()

    def parse_power(self) -> Node:
        # Left associative - First take number until figure outing the ^.
        # After that, take next number also and move that to left side.
        left = self.parse_factor()
        while self.match("OP", "^"):
            right = self.parse_factor()
            left = BinOp("^", left, right)
        return left

    def parse_factor(self) -> Node:
        if self.check("INT"):
            tok = self.advance()
            return Num(int(tok.value))
        if self.match("KEYWORD", "true"):
            return Bool(True)
        if self.match("KEYWORD", "false"):
            return Bool(False)
        if self.check("IDENT"):
            name = self.advance().value
            if self.match("OP", "("):       # a name followed by "(" is a call
                arg = self.parse_expr()
                self.expect("OP", ")")
                return Call(name, arg)
            return Var(name)
        if self.match("OP", "("):
            node = self.parse_expr()
            self.expect("OP", ")")
            return node
        tok = self.peek()
        raise ParseError(tok.line, tok.col, "an expression")


def parse(source: str) -> Node:
    return Parser(tokenize(source)).parse_program()
