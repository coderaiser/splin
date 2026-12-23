import torch
from torch.nn.utils import clip_grad_norm_

torch.nn.utils.clip_grad_norm_(p, 1.0)
clip_grad_norm_(p, 1.0)
