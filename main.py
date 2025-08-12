class ArithmethicSolver:
    operation_type = "Algebraic"
    def __init__(self,a,b,c):
        self.a = a
        self.b = b
        self.c = c

    def solve_expression(self):
        return(self.a+self.b)** 2- self.c
    
    @classmethod
    def setoperation_type(cls,new_type):
        cls.operation_type = new_type

    @staticmethod
    def display_expression():
        (print("Expression:(a+b)^-c"))

if __name__ == "__main__":
    solver = ArithmethicSolver (3,4,5)

    print(f"Operation Tpe:{ArithmethicSolver.operation_type}")
    
    result = solver.solve_expression
    print(f"Result:{result}")

    ArithmethicSolver.setoperation_type("Polynomial")
    print(f"Update operation Type:{ArithmethicSolver.operation_type}")

    print(f"Operation Type:{ArithmethicSolver.operation_type}")

    ArithmethicSolver.display_expression()