from download import download_hf_model


def main():
    download_hf_model(
        "unsloth/Qwen3-4B-Instruct-2507-GGUF",
        "Qwen3-4B-Instruct-2507-UD-Q8_K_XL.gguf"
    )


if __name__ == "__main__":
    main()
