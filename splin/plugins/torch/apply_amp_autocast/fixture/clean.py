import torch
from torch.cuda import amp
from torch.cuda.amp import autocast

torch.amp.autocast('cuda')
torch.cuda.amp.autocast(True)
amp.autocast()
autocast(True)
