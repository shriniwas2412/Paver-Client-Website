"""Minifies the site's scripts and stylesheet with the Python standard library (no Node build chain).

Sources (edit these):        assets/js/core.js, home.js, home-hi.js, motion.js, assets/css/site.css, home.css
Outputs (pages load these):  the same names with .min before the extension. home.*, motion.* load on the home page only,
                             and home-hi.* only there and only for visitors who choose Hindi.

Both minifiers are deliberately conservative. They only remove comments and whitespace; they never rename,
reorder or rewrite code. The JavaScript minifier keeps every line break that could matter to automatic
semicolon insertion, and leaves strings, template literals and regular expression literals untouched.
"""
import json, re

_ID = re.compile(r"[A-Za-z0-9_$\\]")
# after one of these keywords a "/" starts a regular expression, not a division
_REGEX_KW = {"return", "typeof", "instanceof", "in", "of", "new", "delete", "void", "throw", "case", "do", "else", "yield", "await"}

def _is_id(ch):
    return bool(ch) and (_ID.match(ch) is not None or ord(ch) > 127)

def minify_js(src):
    out = []            # output chunks
    last = ""           # last significant output character
    last_word = ""      # last identifier or keyword written
    pending_ws = None   # None, " " or "\n": whitespace seen since the last token
    i, n = 0, len(src)

    last_regex = False  # the last token was a regular expression literal

    def emit(tok, regex=False):
        nonlocal last, pending_ws, last_regex
        if pending_ws is not None and out:
            a, b = last, tok[0]
            if pending_ws == "\n":
                # a line break is dropped only where it cannot end a statement: after a token that needs
                # more to follow, or before one that cannot start a statement. Elsewhere it is kept, so
                # automatic semicolon insertion (after "return", "i++" and the like) behaves as before.
                if not (a in ";,{([=:?&|!<>*%^~" or b in ")]},;.?:"):
                    out.append("\n")
            elif (_is_id(a) and _is_id(b)) or (a in "+-/" and b == a) or (last_regex and _is_id(b)):
                out.append(" ")
        pending_ws = None
        out.append(tok)
        last, last_regex = tok[-1], regex

    def regex_allowed():
        if not last: return True
        if _is_id(last): return last_word in _REGEX_KW
        return last not in ")]}"

    while i < n:
        ch = src[i]
        if ch in " \t\r\n\f\v":
            j = i
            while j < n and src[j] in " \t\r\n\f\v": j += 1
            ws = "\n" if "\n" in src[i:j] else " "
            if pending_ws != "\n": pending_ws = ws
            i = j
            continue
        if src.startswith("//", i):
            j = src.find("\n", i)
            i = n if j < 0 else j
            continue
        if src.startswith("/*", i):
            j = src.find("*/", i + 2)
            if j < 0: raise ValueError("unterminated comment")
            ws = "\n" if "\n" in src[i:j] else " "
            if pending_ws != "\n": pending_ws = ws
            i = j + 2
            continue
        if ch in "'\"":
            j = i + 1
            while j < n and src[j] != ch:
                if src[j] == "\\": j += 1
                elif src[j] == "\n": raise ValueError("unterminated string")
                j += 1
            emit(src[i:j + 1]); last_word = ""; i = j + 1
            continue
        if ch == "`":
            j, depth = i + 1, 0
            while j < n:
                c = src[j]
                if c == "\\": j += 2; continue
                if depth == 0 and c == "`": break
                if c == "$" and src.startswith("${", j): depth += 1; j += 2; continue
                if depth and c == "}": depth -= 1
                j += 1
            if j >= n: raise ValueError("unterminated template literal")
            emit(src[i:j + 1]); last_word = ""; i = j + 1
            continue
        if ch == "/" and regex_allowed():
            j, in_class = i + 1, False
            while j < n:
                c = src[j]
                if c == "\\": j += 2; continue
                if c == "\n": raise ValueError("unterminated regular expression")
                if c == "[": in_class = True
                elif c == "]": in_class = False
                elif c == "/" and not in_class: break
                j += 1
            j += 1
            while j < n and _is_id(src[j]): j += 1   # flags
            emit(src[i:j], regex=True); last_word = ""; i = j
            continue
        if _is_id(ch):
            j = i
            while j < n and _is_id(src[j]): j += 1
            word = src[i:j]
            emit(word); last_word = word; i = j
            continue
        emit(ch); last_word = ""; i += 1
    return "".join(out).strip() + "\n"

def minify_css(src):
    out, i, n = [], 0, len(src)
    while i < n:                                   # drop comments, keep strings exactly
        ch = src[i]
        if src.startswith("/*", i):
            j = src.find("*/", i + 2)
            i = n if j < 0 else j + 2
            out.append(" ")
            continue
        if ch in "'\"":
            j = i + 1
            while j < n and src[j] != ch:
                if src[j] == "\\": j += 1
                j += 1
            out.append("\0" + src[i:j + 1] + "\0")
            i = j + 1
            continue
        out.append(ch); i += 1
    parts = "".join(out).split("\0")
    for k in range(0, len(parts), 2):              # even parts are outside strings
        s = re.sub(r"\s+", " ", parts[k])
        s = re.sub(r" ?([{};,>]) ?", r"\1", s)     # never "+", "-" or "~": calc() needs the spaces around + and -
        s = re.sub(r": ", ":", s)                  # after a colon only; a space before one can be a descendant combinator
        s = s.replace(";}", "}")
        parts[k] = s
    return "".join(parts).strip() + "\n"

ASSETS = [("assets/js/core.js", "assets/js/core.min.js", minify_js),
          ("assets/js/home.js", "assets/js/home.min.js", minify_js),
          ("assets/js/home-hi.js", "assets/js/home-hi.min.js", minify_js),
          ("assets/js/motion.js", "assets/js/motion.min.js", minify_js),
          ("assets/css/site.css", "assets/css/site.min.css", minify_css),
          ("assets/css/home.css", "assets/css/home.min.css", minify_css)]

def build_min():
    """Writes the minified assets. Only rewrites an output when its content changes, so file times stay stable."""
    for src, dst, fn in ASSETS:
        text = open(src, encoding="utf-8").read()
        if src.endswith("home-hi.js"):   # the pages that exist in Hindi, so the home page can link to them
            from .hindi import HI_PAIRS
            assert "const PAGES = {};" in text
            text = text.replace("const PAGES = {};", "const PAGES = " + json.dumps(HI_PAIRS, separators=(",", ":")) + ";")
        text = fn(text)
        try:
            if open(dst, encoding="utf-8").read() == text: continue
        except FileNotFoundError:
            pass
        open(dst, "w", encoding="utf-8").write(text)
