import torch
from torch.amp import GradScaler


def f(scaler: GradScaler):
    a = GradScaler('cuda')
    b = torch.amp.GradScaler('cuda', enabled=use_amp)
