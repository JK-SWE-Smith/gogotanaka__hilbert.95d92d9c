
from sly import Parser
from hilbert.CalcLexer import CalcLexer
from hilbert.CalcEnv import CalcEnv
import hilbert.decorator as decorator
import math
from sympy import sin, cos, tan, log, exp, pi, oo, I, diff, Symbol, integrate, limit

class CalcParser(Parser):
    tokens = CalcLexer.tokens
    precedence = ('left', PLUS, MINUS), ('left', TIMES, DIVIDE), ('right',
        UMINUS)

    def __init__(self):
        """Initialize the parser with an environment"""
        self.env = CalcEnv()

    def makeList(self, term_or_terms):
        """Convert a single term or list of terms into a list"""
        if isinstance(term_or_terms, list):
            return term_or_terms
        return [term_or_terms]

    @_('VAR "=" expr')
    def statement(self, p):
        """Handle variable assignment: VAR = expr"""
        self.env[p.VAR] = p.expr
        return p.expr

    @_('FUNC_VAR "(" expr ")" "=" expr')
    def statement(self, p):
        """Handle function definition: FUNC_VAR(expr) = expr"""
        # Store function definition in environment
        self.env.define_function(p.FUNC_VAR, (p.expr0, p.expr1))
        return p.expr1

    @_('expr')
    def statement(self, p):
        """Handle expression statement"""
        return p.expr

    @_('expr PLUS expr')
    def expr(self, p):
        """Handle addition: expr + expr"""
        return p.expr0 + p.expr1

    @_('expr MINUS expr')
    def expr(self, p):
        """Handle subtraction: expr - expr"""
        return p.expr0 - p.expr1

    @_('expr TIMES expr')
    def expr(self, p):
        """Handle multiplication: expr * expr"""
        return p.expr0 * p.expr1

    @_('expr DIVIDE expr')
    def expr(self, p):
        """Handle division: expr / expr"""
        return p.expr0 / p.expr1

    @_('expr EXPO expr')
    def expr(self, p):
        """Handle exponentiation: expr ** expr"""
        return p.expr0 ** p.expr1

    @_('MINUS expr %prec UMINUS')
    def expr(self, p):
        """Handle unary minus: -expr"""
        return -p.expr

    @_('FUNC_VAR "(" expr ")"')
    def expr(self, p):
        """Handle function call: FUNC_VAR(expr)"""
        func = self.env.get_function(p.FUNC_VAR)
        if func:
            return func(p.expr)
        # If not found in env, try to evaluate as sympy function
        return self.env.evaluate_function(p.FUNC_VAR, p.expr)

    @_('"(" expr ")"')
    def expr(self, p):
        """Handle parenthesized expression: (expr)"""
        return p.expr

    @_('BUILD_IN_FUNC_VAR "(" expr ")"')
    def expr(self, p):
        """Handle built-in function call: BUILD_IN_FUNC_VAR(expr)"""
        return self.env.evaluate_build_in(p.BUILD_IN_FUNC_VAR, p.expr)

    @_('NUMBER')
    def expr(self, p):
        """Handle numeric literal"""
        return p.NUMBER

    @_('CONSTANT')
    def expr(self, p):
        """Handle constant (pi, oo, I)"""
        return self.env.get_constant(p.CONSTANT)

    @_('VAR')
    def expr(self, p):
        """Handle variable reference"""
        return self.env[p.VAR]

    @_('expr VAR')
    def expr(self, p):
        """Handle implicit multiplication: expr VAR"""
        return p.expr * self.env[p.VAR]

    @_('"d" DIVIDE "d" VAR "(" expr ")"')
    def expr(self, p):
        """Handle derivative: d/dVAR(expr)"""
        x = Symbol(p.VAR)
        return diff(p.expr, x)

    @_('"d" FUNC_VAR DIVIDE "d" VAR')
    def expr(self, p):
        """Handle derivative of function: dFUNC_VAR/dVAR"""
        x = Symbol(p.VAR)
        func = self.env.get_function(p.FUNC_VAR)
        if func:
            # func is a tuple of (arg_expr, body_expr)
            arg, body = func
            return diff(body, Symbol(arg))
        return diff(p.FUNC_VAR, x)

    @_('"S" "(" expr "d" VAR ")"')
    def expr(self, p):
        """Handle integral: S(expr dVAR)"""
        x = Symbol(p.VAR)
        return integrate(p.expr, x)

    @_('"S" "(" FUNC_VAR "d" VAR ")"')
    def expr(self, p):
        """Handle integral of function: S(FUNC_VAR dVAR)"""
        x = Symbol(p.VAR)
        func = self.env.get_function(p.FUNC_VAR)
        if func:
            arg, body = func
            return integrate(body, Symbol(arg))
        return integrate(p.FUNC_VAR, x)

    @_("LIMIT_SYM '[' expr R_ARROW expr ']' '(' expr ')'")
    def expr(self, p):
        """Handle limit: lim[expr -> expr](expr)"""
        x = p.expr0
        approaching = p.expr1
        target_expr = p.expr2
        return limit(target_expr, x, approaching)

    @_('expr "," expr')
    def expr(self, p):
        """Handle comma-separated expressions (create list)"""
        return self.makeList([p.expr0, p.expr1])

    @_('CONSTANT "=" expr')
    def statement(self, p):
        """Handle constant assignment: CONSTANT = expr"""
        self.env.define_constant(p.CONSTANT, p.expr)
        return p.expr
