import re 

class dual_ascent:
    
    def __init__(self,number) -> None:
        self.name = "Dual ascent program: " + str(number)
        self.primal = {
            "x^2": 0,
            "x": 0,
            "constant": 0,
            "constaint_cost": 0,
            "constraint_bound": 0,
            "argmin_lagrangian": 0,
            }
        self.nb_obj = 0 
        self.quadratic_variable_coefficient = 0
        self.non_square_coefficient = 0 
        self.Constant = 0
        self.cost_objective = 0
        self.Matrix_constraint = 0
        self.gradient = 0 
        self.b = 0
        
    def rename(self, new_name):
        self.name = new_name
        
    def display_primal_program(self):
        print("Primal program:")
        print("Minimize: ")
        print("f(x) = " + str(self.primal["x^2"]) + "x^2 + " + str(self.primal["x"]) + "x + " + str(self.primal["constant"]))
        print("Subject to: ")
        print(str(self.primal["constraint_cost"]) + "x >= " + str(self.primal["constraint_bound"]))
        
        

        
    def checknumber(self,lignes,indice):
        ParsedList = []
        compteur1 = 0
        compteur2 = 0
        while(lignes[indice][compteur1] != "," and lignes[indice][compteur2] != ","):
              while(lignes[indice][compteur2] != ","):
                    compteur2 += 1
              print(lignes[indice][compteur1:compteur2])
              ParsedList.append(int(lignes[indice][compteur1:compteur2]))
              compteur1 = compteur2 + 1
              compteur2 = compteur1

   
              if compteur1 > len(lignes[indice]) - 1:
                    break
        return ParsedList
        
    def read_data(self,text):
        index_word = 0
        dictionnary_word = [
        "nb_obj",
        "x^2",
        "x",
        "constant","constraint_cost","constraint_bound","argmin_lagrangian"]
        fichier = open(text, "r",encoding="utf8")
        lines = fichier.readlines()
        lines = [lines[i] for i in range(len(lines)) if lines[i] != "\n"]
        lines = [ re.sub("\n", "", lines[i]) for i in range(len(lines))]
        lines = [re.sub(":", "", lines[i]) for i in range(len(lines))]
        for w in dictionnary_word:
            for i in range(len(lines)):
                if w in lines[i]:
                    index_word = i + 1
                    self.primal[w] = float(lines[index_word])
        print("lines: ", lines)
        
        
    def conjugate_function(self,lamda): 
        result = 0 
        if self.history["x^2"] > 0:
            result = (self.history["constraint_cost"] * lamda - self.history["cosntraint_bound"]) / (2 * self.history["x^2"])
        else:
            result = self.history["constraint_cost"] * lamda - self.history["cosntraint_bound"]
        return result
    
    
    def lambda_update(self,lamda,step_size):
        new_lamda = lamda + step_size * (self.history["constraint_cost"] * self.history["argmin_lagrangian"] - self.history["constraint_bound"])
        if new_lamda < 0:
            new_lamda = 0
        return new_lamda
    
    
    def solve_dual_ascent(self,initial_lambda,step_size,max_iter):
        lamda = initial_lambda
        self.history = self.primal.copy()
        for k in range(max_iter):
            self.history["argmin_lagrangian"] = self.conjugate_function(lamda)
            lamda = self.lambda_update(lamda,step_size)
        return lamda, self.history["argmin_lagrangian"]
    