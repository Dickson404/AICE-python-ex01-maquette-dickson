def solution(board):
    
    lignes = len(board)
    colonnes = len(board[0])
    nombres_faces_visibles = 0
    for i in range(lignes):
        for j in range(colonnes):
            if board[i][j] > 0:
                #on ne peut pas avoir un nombres négatif de cubes, donc si le nombre de cubes > 0, on a un haut et un bas
                nombres_faces_visibles += 2  # Haut et bas
                if i == 0:
                    nombres_faces_visibles += board[i][j]  # Face avant
                else:
                    nombres_faces_visibles += max(board[i][j] - board[i - 1][j], 0)  # Face avant par rapport à la ligne précédente
                if i == lignes - 1:
                    nombres_faces_visibles += board[i][j]  # Face arrière
                else:
                    nombres_faces_visibles += max(board[i][j] - board[i + 1][j], 0)  # Face arrière par rapport à la ligne suivante
                if j == 0:
                    nombres_faces_visibles += board[i][j]  # Face gauche
                else:
                    nombres_faces_visibles += max(board[i][j] - board[i][j - 1], 0)  # Face gauche par rapport à la colonne précédente
                if j == colonnes - 1:
                    nombres_faces_visibles += board[i][j]  # Face droite
                else:
                    nombres_faces_visibles += max(board[i][j] - board[i][j + 1], 0)  # Face droite par rapport à la colonne suivante
    return nombres_faces_visibles


board = [
    [1, 2],
    [0, 1]
]

print(solution(board))
print(solution([[3]]))             # Une seule case
print(solution([[1, 2, 3]]))       # Une ligne
print(solution([[1], [2], [3]]))  # Une colonne
print(solution([[0, 0], [0, 0]]))  # Plateau vide
print(solution([[2, 2]]))         # Voisins égaux
print(solution([[1, 3]]))         # Voisins différents
print(solution([[]]))