import torch

q, r = torch.qr(a)
torch.qr(a, some=False)
torch.qr(a, some=True)
