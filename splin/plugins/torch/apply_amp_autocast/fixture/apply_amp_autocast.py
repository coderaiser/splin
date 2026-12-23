import torch
from torch.cuda.amp import GradScaler, autocast

with autocast():
    pass

with torch.cuda.amp.autocast(enabled=use_amp):
    pass

with torch.cpu.amp.autocast():
    pass
