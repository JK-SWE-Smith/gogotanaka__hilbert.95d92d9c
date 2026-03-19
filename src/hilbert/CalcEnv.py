from sympy import Symbol

class CalcEnv:

    def __init__(self):
        """Initialize the calculator environment with empty variable and function storage."""
        self._vars = {}
        self._funcs = {}

    def getVar(self, var):
        """Get the value of a variable.
        
        Args:
            var: The variable name (Symbol or string)
            
        Returns:
            The value of the variable, or None if not found.
        """
        return self._vars.get(var, None)

    def setVar(self, var, val):
        """Set the value of a variable.
        
        Args:
            var: The variable name (Symbol or string)
            val: The value to set
        """
        self._vars[var] = val

    def getFunc(self, var):
        """Get a function from the environment.
        
        Args:
            var: The function name (Symbol or string)
            
        Returns:
            The function hash/dictionary, or None if not found.
        """
        return self._funcs.get(var, None)

    def setFunc(self, var, func_hash):
        """Set a function in the environment.
        
        Args:
            var: The function name (Symbol or string)
            func_hash: The function definition (typically a dictionary with function info)
        """
        self._funcs[var] = func_hash
