from huggingface_hub import HfFolder


def get_token():
    return HfFolder.get_token()
