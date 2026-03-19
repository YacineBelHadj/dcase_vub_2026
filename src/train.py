import random
import torch
import numpy as np

from src.config import settings


def set_seed(seed: int) -> None:
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)


def resolve_device() -> torch.device:
    accelerator = settings.device.accelerator
    if accelerator == "auto":
        if torch.cuda.is_available():
            return torch.device("cuda")
        if torch.backends.mps.is_available():
            return torch.device("mps")
        return torch.device("cpu")
    return torch.device(accelerator)


def main() -> None:
    set_seed(settings.training.seed)
    device = resolve_device()

    print(f"Environment : {settings.current_env}")
    print(f"Device      : {device}")
    print(f"Epochs      : {settings.training.epochs}")
    print(f"Batch size  : {settings.training.batch_size}")
    print(f"LR          : {settings.training.learning_rate}")

    # --- build your model, dataloader, optimizer here ---


if __name__ == "__main__":
    main()
