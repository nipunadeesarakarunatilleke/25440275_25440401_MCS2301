"""Recursive-descent parser for MiniLang (Task 2) - TO BE WRITTEN.

The helper methods below handle the token stream and produce parse errors
in the required format. Write one parse_... method per nonterminal of your
grammar (grammar.ebnf), and rewrite left-recursive rules as loops
(left-associative) or right recursion (right-associative).
"""
from .ast_nodes import Node, Num, BinOp, Neg, Bool, Call, Var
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
        # TODO: implement your grammar, starting from the lowest-precedence
        # level (let / if / fun, then or, and, not, comparison, ...).
        return self.parse_sum()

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
