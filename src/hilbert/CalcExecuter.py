from hilbert.CalcLexer import CalcLexer
from hilbert.CalcParser import CalcParser

from hilbert.CalcLexer import CalcLexer
from hilbert.CalcParser import CalcParser

class CalcExecuter:

    def __init__(self):
        """Initialize the calculator executer with lexer and parser"""
        self.lexer = CalcLexer()
        self.parser = CalcParser()

    def call(self, text):
        """Parse and execute the given text expression"""
        # Tokenize the input text
        self.lexer.tokenize(text)
        
        # Parse the tokens to get the parse tree
        tree = self.parser.parse()
        
        # Evaluate the parse tree and return the result
        return self.evaluate(tree)
    
    def evaluate(self, node):
        """Evaluate a parse tree node recursively"""
        # If the node has children, it's an expression node
        if hasattr(node, 'children') and node.children:
            # Handle binary operations (3 children: left, op, right)
            if len(node.children) == 3:
                left = self.evaluate(node.children[0])
                op = node.children[1].getText()
                right = self.evaluate(node.children[2])
                
                if op == '+':
                    return left + right
                elif op == '-':
                    return left - right
                elif op == '*':
                    return left * right
                elif op == '/':
                    return left / right
            # Handle unary operations or single child
            elif len(node.children) == 2:
                # Could be unary minus or similar
                op = node.children[0].getText()
                if op == '-':
                    return -self.evaluate(node.children[1])
            # Handle single child (parenthesized expression or single value)
            elif len(node.children) == 1:
                return self.evaluate(node.children[0])
        
        # If it's a leaf node, try to parse as a number
        try:
            text = node.getText()
            return float(text)
        except (ValueError, AttributeError):
            return 0
