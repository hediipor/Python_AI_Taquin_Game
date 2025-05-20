from copy import deepcopy
import time
import tkinter as tk


t = [[1, 2, 3], [8, 6, 0], [7, 5, 4]]  # etat initiale
tf = [[1, 2, 3], [8, 0, 4], [7, 6, 5]]  # etat finale


def estEtatFinal(t, tf):
    return t == tf


def position_case_vide(t):
    for row in range(len(t)):
        for col in range(len(t[row])):
            if t[row][col] == 0:
                return (row, col)


def numero(t, x, y):
    return t[x][y]


def permuter(t, pos, move):
    temp = deepcopy(t)
    i, j = pos  # ancienne position de vide
    x, y = move  # nouvelle position de vide
    # permutation, the python way
    temp[i][j], temp[x][y] = temp[x][y], temp[i][j]
    return temp


def afficher(t):
    print()
    for i in range(len(t)):
        for j in range(len(t[i])):
            print('+-----', end='')
        print('+')
        for j in range(len(t[i])):
            if t[i][j] != 0:
                print('| ', t[i][j], ' ', end='')
            else:
                print('|     ', end='')
        print('|')
    for j in range(len(t[i])):
        print('+-----', end='')
    print('+')


def valid(x, y):
    return x > -1 and x < 3 and y > -1 and y < 3


def transitions(t):
    pos = position_case_vide(t)
    liste = []
    x = [1, 0, -1, 0]
    y = [0, 1, 0, -1]
    for i in range(4):
        if (valid(pos[0]+x[i], pos[1]+y[i])):
            liste.append([pos[0]+x[i], pos[1]+y[i]])
    derive = []
    for i in liste:
        derive.append(permuter(t, pos, i))
    return derive


def valid(x, y):
    return x > -1 and x < 3 and y > -1 and y < 3


def transitions(t):
    pos = position_case_vide(t)
    liste = []
    x = [1, 0, -1, 0]
    y = [0, 1, 0, -1]
    for i in range(4):
        if (valid(pos[0]+x[i], pos[1]+y[i])):
            liste.append([pos[0]+x[i], pos[1]+y[i]])
    derive = []
    for i in liste:
        derive.append(permuter(t, pos, i))
    return derive


trace = []
visited = []
success = False


def dfs(t, tf):
    global success
    if (success == False and t not in visited):
        trace.append(t)
        if estEtatFinal(t, tf):
            success = True
        visited.append(t)
        tab = transitions(t)
        for i in tab:
            if i not in visited and success == False:
                dfs(i, tf)


dfs(t, tf)
niveaux = 0
for i in trace:
    print()
    print('** pas', niveaux, ' : **')
    afficher(i)
    niveaux += 1
print("\n --> Goal trouvé aprés", niveaux-1, " iterations .")


def bfs(t, tf):
    visited = []
    queue = []
    queue.append(t)
    visited.append(t)
    trace = []
    while queue:
        f = queue.pop(0)

        if estEtatFinal(f, tf):
            trace.append(f)
            success = True
            break
        trace.append(f)
        trs = transitions(f)
        for j in trs:
            if j not in visited:
                visited.append(j)
                queue.append(j)
    return trace


niveaux = 0
trace = bfs(t, tf)
for i in trace:
    print()
    print('** pas', niveaux, ': **')
    afficher(i)
    niveaux += 1
print("\n --> Goal trouvé aprés en largeur", niveaux-1, " iterations . \n")


# ...

# Fonction pour afficher l'état du jeu de taquin sur la fenêtre
def afficher_sur_fenetre(t, canvas):
    canvas.delete("all")
    for i in range(len(t)):
        for j in range(len(t[i])):
            if t[i][j] != 0:
                canvas.create_rectangle(
                    j*50, i*50, j*50+50, i*50+50, fill="white")
                canvas.create_text(
                    j*50+25, i*50+25, text=str(t[i][j]), font=("Arial", 24))
            else:
                canvas.create_rectangle(
                    j*50, i*50, j*50+50, i*50+50, fill="grey")
    canvas.update()

# Fonction pour afficher les étapes de l'algorithme DFS sur la fenêtre


def afficher_trace(t, canvas):
    for i in range(len(t)):
        afficher_sur_fenetre(t[i], canvas)
        time.sleep(1)
    canvas.create_text(150, 200, text="Goal trouvé après " +
                       str(len(t)-1) + " itérations", font=("Arial", 16))


# Créer la fenêtre
root = tk.Tk()
root.geometry("300x400")
root.title("Jeu de Taquin")

# Créer le canvas pour afficher le jeu de taquin
canvas = tk.Canvas(root, width=150, height=150)
canvas.pack()

# Afficher l'état initial et final
afficher_sur_fenetre(t, canvas)
time.sleep(2)
afficher_sur_fenetre(tf, canvas)
time.sleep(2)

# Appliquer l'algorithme DFS et afficher les étapes sur la fenêtre
trace = []
visited = []
success = False
dfs(t, tf)
afficher_trace(trace, canvas)

time.sleep(3)
success = False
trace = bfs(t, tf)
afficher_trace(trace, canvas)
root.mainloop()
