import torch
from torch.cuda.amp import GradScaler


def f(scaler: GradScaler):
    a = GradScaler()
    b = torch.cuda.amp.GradScaler(enabled=use_amp)
