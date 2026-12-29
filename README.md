# MiniLang

MCS2301 Principles of Programming Languages, group assignment. MiniLang is a small expression language with a hand-written parser, a type checker and an interpreter that supports static and dynamic scoping.

## Group members

| Name | Index number |
|---|---|
| N.D. Karunatilleke | 25440275 |
| C.S.P. Silva | 25440401 |

## Video

Unlisted YouTube video: https://youtu.be/IxJRVFuQlQA

## Variant

| Digit | Value | Taken from | Extra construct |
|---|---|---|---|
| d1 | 5 | 25440275 | A: unary minus, `-e` |
| d2 | 1 | 25440401 | B: modulo, `e1 % e2` |

- d1 is odd, so `^` is left-associative: `2 ^ 3 ^ 2` = 64. 
- Unary minus binds tighter than `*` `/` `%` but looser than `^`: `-2 ^ 2` = -4.
- `%` has the same level and associativity as `*` and `/`. The result takes the sign of the left operand: `(0 - 7) % 2` = -1.

## Requirements and build

Python 3.10 or later. The program uses the standard library only, so there is no build command and nothing to install. Run all commands from the root folder of the repository.

## Usage

    python minilang.py ast FILE                   # print the AST as an S-expression
    python minilang.py check FILE                 # print OK or the type error
    python minilang.py run FILE --scope=static    # evaluate with static scoping
    python minilang.py run FILE --scope=dynamic   # evaluate with dynamic scoping

Errors are printed on one line:

    PARSE ERROR at <line>:<col>: expected <token>
    TYPE ERROR: <message>
    RUNTIME ERROR: <message>

## Running the tests

    python run_tests.py                 # every .ml file under tests/
    python run_tests.py tests/public    # the public tests only
    python run_tests.py tests/own       # our own tests only

The runner prints PASS or FAIL for each expectation and writes every command and its actual output to `results.txt`. The expected output of each test is in the `# expect` comments at the top of its file.

The exact commands to run each test are below.

### Public tests

    # 01: arithmetic precedence
    python minilang.py ast tests/public/01_arithmetic.ml
    python minilang.py check tests/public/01_arithmetic.ml
    python minilang.py run tests/public/01_arithmetic.ml --scope=static
    python minilang.py run tests/public/01_arithmetic.ml --scope=dynamic

    # 02: let, if, comparison and boolean operators
    python minilang.py ast tests/public/02_let_if.ml
    python minilang.py check tests/public/02_let_if.ml
    python minilang.py run tests/public/02_let_if.ml --scope=static
    python minilang.py run tests/public/02_let_if.ml --scope=dynamic

    # 03: static and dynamic scoping give different results
    python minilang.py ast tests/public/03_scoping.ml
    python minilang.py check tests/public/03_scoping.ml
    python minilang.py run tests/public/03_scoping.ml --scope=static
    python minilang.py run tests/public/03_scoping.ml --scope=dynamic

    # 04: type error
    python minilang.py ast tests/public/04_type_error.ml
    python minilang.py check tests/public/04_type_error.ml

    # 05: parse error
    python minilang.py ast tests/public/05_parse_error.ml

### Our own tests

#### Programs that run successfully

    python minilang.py ast tests/own/01_power_left.ml
    python minilang.py check tests/own/01_power_left.ml
    python minilang.py run tests/own/01_power_left.ml --scope=static
    python minilang.py run tests/own/01_power_left.ml --scope=dynamic

    python minilang.py ast tests/own/02_unary_minus.ml
    python minilang.py check tests/own/02_unary_minus.ml
    python minilang.py run tests/own/02_unary_minus.ml --scope=static
    python minilang.py run tests/own/02_unary_minus.ml --scope=dynamic

    python minilang.py ast tests/own/03_modulo.ml
    python minilang.py check tests/own/03_modulo.ml
    python minilang.py run tests/own/03_modulo.ml --scope=static
    python minilang.py run tests/own/03_modulo.ml --scope=dynamic

    python minilang.py ast tests/own/04_negative_division.ml
    python minilang.py check tests/own/04_negative_division.ml
    python minilang.py run tests/own/04_negative_division.ml --scope=static
    python minilang.py run tests/own/04_negative_division.ml --scope=dynamic

    python minilang.py ast tests/own/05_function_calls.ml
    python minilang.py check tests/own/05_function_calls.ml
    python minilang.py run tests/own/05_function_calls.ml --scope=static
    python minilang.py run tests/own/05_function_calls.ml --scope=dynamic

    python minilang.py ast tests/own/13_boolean_precedence.ml
    python minilang.py check tests/own/13_boolean_precedence.ml
    python minilang.py run tests/own/13_boolean_precedence.ml --scope=static
    python minilang.py run tests/own/13_boolean_precedence.ml --scope=dynamic

    python minilang.py ast tests/own/14_left_associative.ml
    python minilang.py check tests/own/14_left_associative.ml
    python minilang.py run tests/own/14_left_associative.ml --scope=static
    python minilang.py run tests/own/14_left_associative.ml --scope=dynamic

    python minilang.py ast tests/own/15_brackets.ml
    python minilang.py check tests/own/15_brackets.ml
    python minilang.py run tests/own/15_brackets.ml --scope=static
    python minilang.py run tests/own/15_brackets.ml --scope=dynamic

    python minilang.py ast tests/own/16_repeated_prefix.ml
    python minilang.py check tests/own/16_repeated_prefix.ml
    python minilang.py run tests/own/16_repeated_prefix.ml --scope=static
    python minilang.py run tests/own/16_repeated_prefix.ml --scope=dynamic

    python minilang.py ast tests/own/17_and_or_left.ml
    python minilang.py check tests/own/17_and_or_left.ml
    python minilang.py run tests/own/17_and_or_left.ml --scope=static
    python minilang.py run tests/own/17_and_or_left.ml --scope=dynamic

    python minilang.py ast tests/own/37_shadowing.ml
    python minilang.py check tests/own/37_shadowing.ml
    python minilang.py run tests/own/37_shadowing.ml --scope=static
    python minilang.py run tests/own/37_shadowing.ml --scope=dynamic

    python minilang.py ast tests/own/38_short_circuit.ml
    python minilang.py check tests/own/38_short_circuit.ml
    python minilang.py run tests/own/38_short_circuit.ml --scope=static
    python minilang.py run tests/own/38_short_circuit.ml --scope=dynamic

#### Static and dynamic scoping give different results

    python minilang.py ast tests/own/06_scoping_one.ml
    python minilang.py check tests/own/06_scoping_one.ml
    python minilang.py run tests/own/06_scoping_one.ml --scope=static
    python minilang.py run tests/own/06_scoping_one.ml --scope=dynamic

    python minilang.py ast tests/own/07_scoping_two.ml
    python minilang.py check tests/own/07_scoping_two.ml
    python minilang.py run tests/own/07_scoping_two.ml --scope=static
    python minilang.py run tests/own/07_scoping_two.ml --scope=dynamic

#### Type errors

    python minilang.py ast tests/own/08_type_error_argument.ml
    python minilang.py check tests/own/08_type_error_argument.ml

    python minilang.py ast tests/own/09_type_error_undeclared.ml
    python minilang.py check tests/own/09_type_error_undeclared.ml

    python minilang.py ast tests/own/27_type_error_condition.ml
    python minilang.py check tests/own/27_type_error_condition.ml

    python minilang.py ast tests/own/28_type_error_arithmetic.ml
    python minilang.py check tests/own/28_type_error_arithmetic.ml

    python minilang.py ast tests/own/29_type_error_comparison.ml
    python minilang.py check tests/own/29_type_error_comparison.ml

    python minilang.py ast tests/own/30_type_error_boolean.ml
    python minilang.py check tests/own/30_type_error_boolean.ml

    python minilang.py ast tests/own/31_type_error_not.ml
    python minilang.py check tests/own/31_type_error_not.ml

    python minilang.py ast tests/own/32_type_error_minus.ml
    python minilang.py check tests/own/32_type_error_minus.ml

    python minilang.py ast tests/own/33_type_error_body.ml
    python minilang.py check tests/own/33_type_error_body.ml

    python minilang.py ast tests/own/34_type_error_recursion.ml
    python minilang.py check tests/own/34_type_error_recursion.ml

    python minilang.py ast tests/own/35_type_error_not_function.ml
    python minilang.py check tests/own/35_type_error_not_function.ml

    python minilang.py ast tests/own/36_type_error_function_value.ml
    python minilang.py check tests/own/36_type_error_function_value.ml

#### Parse errors

    python minilang.py ast tests/own/10_parse_error_chained.ml

    python minilang.py ast tests/own/11_parse_error_bracket.ml

    python minilang.py ast tests/own/18_parse_error_then.ml

    python minilang.py ast tests/own/19_parse_error_else.ml

    python minilang.py ast tests/own/20_parse_error_operand.ml

    python minilang.py ast tests/own/21_parse_error_extra.ml

    python minilang.py ast tests/own/22_parse_error_name.ml

    python minilang.py ast tests/own/23_parse_error_equals.ml

    python minilang.py ast tests/own/24_parse_error_parameter.ml

    python minilang.py ast tests/own/25_parse_error_exponent.ml

    python minilang.py ast tests/own/26_parse_error_character.ml

#### Run-time errors in both modes

    python minilang.py ast tests/own/12_runtime_error_division.ml
    python minilang.py check tests/own/12_runtime_error_division.ml
    python minilang.py run tests/own/12_runtime_error_division.ml --scope=static
    python minilang.py run tests/own/12_runtime_error_division.ml --scope=dynamic

    python minilang.py ast tests/own/39_runtime_error_modulo.ml
    python minilang.py check tests/own/39_runtime_error_modulo.ml
    python minilang.py run tests/own/39_runtime_error_modulo.ml --scope=static
    python minilang.py run tests/own/39_runtime_error_modulo.ml --scope=dynamic

    python minilang.py ast tests/own/40_runtime_error_exponent.ml
    python minilang.py check tests/own/40_runtime_error_exponent.ml
    python minilang.py run tests/own/40_runtime_error_exponent.ml --scope=static
    python minilang.py run tests/own/40_runtime_error_exponent.ml --scope=dynamic

#### Run-time errors with dynamic scoping only

    python minilang.py ast tests/own/41_dynamic_int_expected.ml
    python minilang.py check tests/own/41_dynamic_int_expected.ml
    python minilang.py run tests/own/41_dynamic_int_expected.ml --scope=static
    python minilang.py run tests/own/41_dynamic_int_expected.ml --scope=dynamic

    python minilang.py ast tests/own/42_dynamic_bool_expected.ml
    python minilang.py check tests/own/42_dynamic_bool_expected.ml
    python minilang.py run tests/own/42_dynamic_bool_expected.ml --scope=static
    python minilang.py run tests/own/42_dynamic_bool_expected.ml --scope=dynamic

    python minilang.py ast tests/own/43_dynamic_not_function.ml
    python minilang.py check tests/own/43_dynamic_not_function.ml
    python minilang.py run tests/own/43_dynamic_not_function.ml --scope=static
    python minilang.py run tests/own/43_dynamic_not_function.ml --scope=dynamic

    python minilang.py ast tests/own/44_dynamic_function_value.ml
    python minilang.py check tests/own/44_dynamic_function_value.ml
    python minilang.py run tests/own/44_dynamic_function_value.ml --scope=static
    python minilang.py run tests/own/44_dynamic_function_value.ml --scope=dynamic

    python minilang.py ast tests/own/45_dynamic_endless_calls.ml
    python minilang.py check tests/own/45_dynamic_endless_calls.ml
    python minilang.py run tests/own/45_dynamic_endless_calls.ml --scope=static
    python minilang.py run tests/own/45_dynamic_endless_calls.ml --scope=dynamic

## Files

| File | Contents |
|---|---|
| `minilang.py` | Command-line entry point |
| `minilang_kit/` | Lexer, AST nodes, errors, parser, type checker and interpreter |
| `grammar.ebnf` | MiniLang grammar |
| `parse_tree.txt` | Parse trees of the three test sentences, one per line |
| `variant.txt` | Variant digits d1 and d2 |
| `tests/` | Test programs: the provided ones in `tests/public/`, ours in `tests/own/` |
| `run_tests.py` | Test runner |
| `results.txt` | Actual output of all tests, generated by `run_tests.py` |
