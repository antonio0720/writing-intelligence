"""Review Python comments or arithmetic locally, without executing source text.

rewrite_comments accepts Python source in the host interpreter's grammar. Offsets
are half-open Unicode character ranges in the original text. math_review accepts
one expression or up to 64 $...$ or $$...$$ regions in prose. All dollar signs
are delimiters. Inside them use decimal numbers, spaces, parentheses, unary +/-
and Python precedence for + - * / // % **. Exponents must be integers in
[-32, 32]. Values are exact rational strings. Neither API writes files.
"""
import ast
from fractions import Fraction
from io import StringIO
import operator
import re
import tokenize

from scripts import wi_revision


def _check_text(text):
    if not isinstance(text, str) or not text.strip() or len(text.encode("utf-8")) > 256000:
        raise ValueError("Provide nonempty UTF-8 text up to 256000 bytes.")


def _inspect_python(text):
    try:
        tokens = []
        comments = []
        strings = 0
        complexity = 0
        for token in tokenize.generate_tokens(StringIO(text).readline):
            # Bound long recursive operator chains before asking Python to parse them.
            if token.type == tokenize.NEWLINE:
                complexity = 0
            elif token.type in (tokenize.OP, tokenize.NAME):
                complexity += 1
                if complexity > 512:
                    raise ValueError("At most 512 operators and names per logical line.")
            name = tokenize.tok_name[token.type]
            if name in ("FSTRING_START", "TSTRING_START"):
                strings += 1
            if token.type == tokenize.COMMENT and not strings:
                comments.append(token)
            else:
                tokens.append((token.type, token.string))
            if name in ("FSTRING_END", "TSTRING_END"):
                strings -= 1
        tree = ast.parse(text, mode="exec", type_comments=True)
        return ast.dump(tree, include_attributes=False), tokens, comments
    except (SyntaxError, tokenize.TokenError, RecursionError, OverflowError) as error:
        raise ValueError("Python source could not be parsed safely.") from error


# Ignore editor and build metadata, including trailing directives on prose.
_DIRECTIVE = re.compile(
    r"^#(?:[^ \t]|\s*(?:[\w.-]+\s*[:=]|region\b|endregion\b|nosec\b|"
    r"noqa\b|nosemgrep\b|SPDX-|copyright\b|coding\b|pragma\b|doctest\b))"
    r"|#.*#|\bcoding\s*[:=]|-\*-", re.I)


def rewrite_comments(text: str) -> dict:
    """Propose standard, neutral edits only within ordinary Python comments."""
    _check_text(text)
    signature, tokens, comments = _inspect_python(text)
    lines = [0] + [m.end() for m in re.finditer("\n", text)]
    # Build one prose-only projection so protections can span comment lines.
    projection = []
    starts = []
    cursor = 0
    for token in comments:
        if _DIRECTIVE.search(token.string):
            continue
        row, col = token.start
        content = token.string[1:]
        starts.append((cursor, lines[row - 1] + col + 1, row))
        projection.append(content)
        cursor += len(content) + 1
    prose = "\n".join(projection)
    mask, _ = wi_revision.protection(prose, [])
    edits, pieces = [], []
    line = cursor = 0
    for edit in wi_revision.candidates(prose, mask, "standard", "neutral"):
        while line + 1 < len(starts) and starts[line + 1][0] <= edit["start"]:
            line += 1
        begin, offset, row = starts[line]
        i, j = offset + edit["start"] - begin, offset + edit["end"] - begin
        if text[i:j] != edit["original"] or j > offset + len(projection[line]):
            raise ValueError("Edit escaped its source comment.")
        edits.append(dict(edit, start=i, end=j, line=row))
        pieces.extend((text[cursor:i], edit["replacement"]))
        cursor = j
    draft = "".join(pieces) + text[cursor:]
    after, code, _ = _inspect_python(draft)
    if signature != after or tokens != code:
        raise ValueError("Python syntax tree or code tokens changed.")
    return dict(status="REVIEW" if edits else "UNCHANGED", language="python",
                draft=draft, edits=edits, ast_unchanged=True, code_tokens_unchanged=True)


_BINARY = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
           ast.Div: operator.truediv, ast.FloorDiv: operator.floordiv,
           ast.Mod: operator.mod, ast.Pow: operator.pow}
_UNARY = {ast.UAdd: operator.pos, ast.USub: operator.neg}


def _value(node, source):
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        # Use the spelling rather than the parser's binary float.
        literal = ast.get_source_segment(source, node)
        if len(literal) > 64:
            raise ValueError("Number exceeds 64 characters.")
        result = Fraction(literal)
    elif isinstance(node, ast.UnaryOp) and type(node.op) in _UNARY:
        result = _UNARY[type(node.op)](_value(node.operand, source))
    elif isinstance(node, ast.BinOp) and type(node.op) in _BINARY:
        left = _value(node.left, source)
        right = _value(node.right, source)
        if isinstance(node.op, ast.Pow) and (right.denominator != 1 or abs(right) > 32):
            raise ValueError("Power must be an integer from -32 through 32.")
        result = Fraction(_BINARY[type(node.op)](left, right))
    else:
        raise ValueError("Unsupported arithmetic syntax.")
    if max(result.numerator.bit_length(), result.denominator.bit_length()) > 1024:
        raise ValueError("Arithmetic exceeds 1024-bit limit.")
    return result


def _expression(text, start, end):
    source = text[start:end].strip()
    if len(source) > 512 or not re.fullmatch(r"[0-9.()+*/% \t\r\n-]+", source):
        raise ValueError("Expected decimal arithmetic up to 512 characters.")
    source = source.replace("\r", " ").replace("\n", " ")
    try:
        tree = ast.parse(source, mode="eval")
        if sum(1 for _ in ast.walk(tree)) > 128:
            raise ValueError("Expression exceeds 128 syntax nodes.")
        result = _value(tree.body, source)
    except (SyntaxError, RecursionError, ArithmeticError) as error:
        raise ValueError("Malformed or undefined arithmetic.") from error
    return dict(start=start, end=end, expression=text[start:end],
                parsed=ast.dump(tree.body), result=str(result))


def math_review(text: str) -> dict:
    """Validate all delimited expressions or one bare expression. Fail as a unit."""
    _check_text(text)
    if "$" not in text:
        expressions = [_expression(text, 0, len(text))]
    else:
        expressions = []
        opening = None
        for match in re.finditer(r"[$]{1,2}", text):
            if opening is None:
                opening = match
            elif opening[0] != match[0]:
                raise ValueError("Mismatched arithmetic delimiters.")
            else:
                if len(expressions) >= 64:
                    raise ValueError("At most 64 expressions per review.")
                expressions.append(_expression(text, opening.end(), match.start()))
                opening = None
        if opening is not None:
            raise ValueError("Unclosed arithmetic delimiter.")
    return dict(status="REVIEW", expressions=expressions)
