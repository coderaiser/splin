import huggingface_hub
from huggingface_hub import hf_hub_download

hf_hub_download('a', 'b', resume_download=True)
huggingface_hub.snapshot_download('a', local_dir_use_symlinks=False, resume_download=True)
