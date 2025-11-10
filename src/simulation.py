import numpy as np
import random

# 0 = empty
# 1 = tree
# 2 = on fire
# 3 = burned

class FirePropagationSimulation:
    def __init__(self, N, outside_temp, p_arbre):
        self._N = N
        self._outside_temp = outside_temp
        self._p_arbre = p_arbre
        self._grid = np.random.choice([0, 1], (self._N, self._N), p=[1 - self._p_arbre, self._p_arbre])
        self.first_step()
        self.tree_on_fire = {}
    
    def first_step(self):
        i = random.randint(0, self._N - 1)
        j = random.randint(0, self._N - 1)
        self._grid[i][j] = 2

    def step(self):
        temp_effect = self.temperature_effect()
        for i in range(self._N):
            for j in range(self._N):
                neighbors_on_fire = self.neighbor_in_fire(i, j)
                if self._grid[i][j] == 1 and neighbors_on_fire > 0 and random.random() < temp_effect * neighbors_on_fire:
                    self._grid[i][j] = 2
        self.set_tree_on_fire()
        return self._grid
                    
    def neighbor_in_fire(self, x, y):
        count = 0
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                if i == 0 and j == 0:
                    continue
                xi, yj = x + i, y + j
                if 0 <= xi < self._N and 0 <= yj < self._N:
                    if self._grid[xi][yj] == 2:
                        count += 1
        return count
    
    def temperature_effect(self):
        dico_temp = {("-inf", 0) : 0, (0, 10) : 0.1, (11, 20) : 0.3, (21, 30) : 0.5, (31, 50) : 0.7, (51, "+inf") : 1.0}
        for (low, high), effect in dico_temp.items():
            if (low == "-inf" or self._outside_temp >= low) and (high == "+inf" or self._outside_temp <= high):
                return effect
        return 0
                    
        
    def set_tree_on_fire(self):
        for i in range(self._N):
            for j in range(self._N):
                if self._grid[i][j] == 2 and (i, j) not in self.tree_on_fire:
                    self.tree_on_fire[(i, j)] = 1
                elif self._grid[i][j] == 2 and (i, j) in self.tree_on_fire:
                    self.tree_on_fire[(i, j)] += 1
                if self.tree_on_fire.get((i, j), 0) >= 3:
                    self._grid[i][j] = 3
                    del self.tree_on_fire[(i, j)]

    @property
    def grid(self):
        return self._grid

    @property
    def grid_size(self):
        return (self._N, self._N)
