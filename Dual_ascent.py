import re 

class dual_ascent:
    
    def __init__(self,number) -> None:
        self.name = "Dual ascent program: " + str(number)
        self.history = {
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
        print("f(x) = " + str(self.history["x^2"]) + "x^2 + " + str(self.history["x"]) + "x + " + str(self.history["constant"]))
        print("Subject to: ")
        print(str(self.history["constraint_cost"]) + "x >= " + str(self.history["constraint_bound"]))
        
        

        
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
                    self.history[w] = float(lines[index_word])
        print("lines: ", lines)
   
        