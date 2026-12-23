import torch
from torch.cuda.amp import GradScaler
from torch.amp import autocast

with autocast('cuda'):
    pass

with torch.amp.autocast('cuda', enabled=use_amp):
    pass

with torch.amp.autocast('cpu'):
    pass
