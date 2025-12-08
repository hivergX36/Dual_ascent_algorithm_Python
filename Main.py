from Dual_ascent import dual_ascent

program = dual_ascent(1)
program.read_data("data.txt ")
program.display_primal_program()
program.solve_dual_ascent(step_size=0.1, max_iter=100)
program.display_solution()
