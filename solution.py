def spiral_matrix(n):
  rows, columns = n, n
  matrix = []
  counter = 1
  for i in range(rows):
      temp = []
      for j in range(columns):
        temp.append(0)
      matrix.append(temp)
  left, right, up, down = 0, n-1, 0, n-1
  while left <= right and up <= down:
    for col1 in range(left, right):
      matrix[up][col1] = counter
      counter+=1
    for rowl in range(up, down+1):
      matrix[rowl][right] = counter
      counter+=1
    right-=1
    for coll in range(right, left-1, -1):
      matrix[down][coll] = counter
      counter+=1
    down-=1
    for row1 in range(down, up, -1):
      matrix[row1][up] = counter
      counter+=1
    up+=1
    left+=1
  for i in range(rows):
      for j in range(columns):
          print(matrix[i][j], end = ",")
      print()

n = int(input())
spiral_matrix(n)
