import torch

x, lu = torch.solve(b, a)
y = torch.linalg.solve(a, b)
z = other.solve(b, a).solution
