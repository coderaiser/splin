import torch
from torch.nn.utils import clip_grad_norm

torch.nn.utils.clip_grad_norm(p, 1.0)
clip_grad_norm(p, 1.0)
