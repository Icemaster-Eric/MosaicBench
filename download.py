from huggingface_hub import hf_hub_download


def download_hf_model(repo_id: str, filename: str) -> str:
    model_path = hf_hub_download(
        repo_id=repo_id,
        filename=filename,
        local_dir="models"
    )
    return model_path
