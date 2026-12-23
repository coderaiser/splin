import torch

q, r = torch.linalg.qr(a)
torch.linalg.qr(a, mode='complete')
torch.linalg.qr(a)
