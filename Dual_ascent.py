import re


class dual_ascent:

    def __init__(self, number) -> None:
        self.name = "Dual ascent program: " + str(number)
        self.primal = {
            "a1x^2": 0,
            "b1x": 0,
            "c1": 0,
            "a2x^2": 0,
            "b2x": 0,
            "c2": 0,
        }
        self.x_opt = 0
        self.lambda_opt = 0
        self.test_quadratic_program = True
        self.test_linear_program = True

    def rename(self, new_name):
        self.name = new_name

    def display_primal_program(self):
        print("Primal program:")
        print("Minimize: ")
        print(
            "f(x) = "
            + str(self.primal["a1x^2"])
            + "x^2 + "
            + str(self.primal["b1x"])
            + "x + "
            + str(self.primal["c1"])
        )
        print("Subject to: ")
        print(
            str(self.primal["a2x^2"])
            + "x^2 + "
            + str(self.primal["b2x"])
            + "x >= "
            + str(self.primal["c2"])
        )

    def checknumber(self, lignes, indice):
        ParsedList = []
        compteur1 = 0
        compteur2 = 0
        while lignes[indice][compteur1] != "," and lignes[indice][compteur2] != ",":
            while lignes[indice][compteur2] != ",":
                compteur2 += 1
            print(lignes[indice][compteur1:compteur2])
            ParsedList.append(int(lignes[indice][compteur1:compteur2]))
            compteur1 = compteur2 + 1
            compteur2 = compteur1

            if compteur1 > len(lignes[indice]) - 1:
                break
        return ParsedList

    def read_data(self, text):
        index_word = 0
        dictionnary_word = ["a1x^2", "b1x", "c1", "a2x^2", "b2x", "c2"]
        fichier = open(text, "r", encoding="utf8")
        lines = fichier.readlines()
        lines = [lines[i] for i in range(len(lines)) if lines[i] != "\n"]
        lines = [re.sub("\n", "", lines[i]) for i in range(len(lines))]
        lines = [re.sub(":", "", lines[i]) for i in range(len(lines))]
        for w in dictionnary_word:
            for i in range(len(lines)):
                if w in lines[i]:
                    index_word = i + 1
                    self.primal[w] = float(lines[index_word])
        print("lines: ", lines)

    def test_quadratic_program(self):
        a1 = self.primal["a1x^2"]
        a2 = self.primal["a2x^2"]
        if a1 != 0 or a2 != 0:
            self.test_quadratic_program = True
        else:
            self.test_quadratic_program = False

    def test_linear_program(self):
        b2 = self.primal["b2x"]
        if b2 != 0:
            self.test_linear_program = True
        else:
            self.test_linear_program = False

    def calulate_solution_linear_programming(self):
        c2 = self.primal["c2"]
        b2 = self.primal["b2x"]
        x = c2 / b2
        return x

    def arg_min_Lagrangian(self, lambda_value):
        x = 0
        a1 = self.primal["a1x^2"]
        b1 = self.primal["b1x"]
        a2 = self.primal["a2x^2"]
        b2 = self.primal["b2x"]
        numerator = b2 * lambda_value - b1
        denominator = 2 * (a1 - lambda_value * a2)
        if denominator != 0:
            x = numerator / denominator
        else:
            print("Denominator is Null, we have a linear program with one constraint.")
            x = 0
        return x

    def lambda_update(self, x, step_size, lambda_value):
        a2 = self.primal["a2x^2"]
        b2 = self.primal["b2x"]
        c2 = self.primal["c2"]
        new_lambda = lambda_value + step_size * (c2 - a2 * x**2 - b2 * x)
        if new_lambda < 0:
            new_lambda = 0
        return new_lambda

    def solve_dual_ascent(self, step_size, max_iter):
        eps = 10**-6
        previous_lambda = 0
        lamda = 0
        x = 0
        if not self.test_quadratic_program:
            if not self.test_linear_program:
                print(
                    "the primal program is not a quadratic program and not a linear program"
                )
                return
            else:
                print("the primal program is a linear program")
                self.x_opt = self.calulate_solution_linear_programming()
                print("The solution of the linear program is: ", self.x_opt)
                return

        for k in range(max_iter):
            x = self.arg_min_Lagrangian(previous_lambda)
            lamda = self.lambda_update(x, step_size, previous_lambda)
            print("Iteration", k, ": lambda =", lamda, ", x =", x)
            if abs(lamda - previous_lambda) < eps:
                print("Convergence achieved after", k, "iterations.")
                break
            previous_lambda = lamda
        self.lambda_opt = lamda
        self.x_opt = x
        print("Optimal lambda:", self.lambda_opt)
        print("Optimal x:", self.x_opt)

    def display_solution(self):
        print("Primal program:")
        print("Minimize: ")
        print(
            "f(x) = "
            + str(self.primal["a1x^2"])
            + "x^2 + "
            + str(self.primal["b1x"])
            + "x + "
            + str(self.primal["c1"])
        )
        print("Subject to: ")
        print(
            str(self.primal["a2x^2"])
            + "x^2 + "
            + str(self.primal["b2x"])
            + "x >= "
            + str(self.primal["c2"])
        )
        print("Optimal solution:")
        print("x_opt =", self.x_opt)
        print("lambda_opt =", self.lambda_opt)
