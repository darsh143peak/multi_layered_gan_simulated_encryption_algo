import torch

from gan.discriminator import Discriminator


class Attacker:

    def __init__(self):

        self.D = Discriminator()

        self.D.eval()


    def try_key(self, key_bytes):

        x = torch.tensor(
            list(key_bytes[:16]),
            dtype=torch.float32
        ).unsqueeze(0)

        out = self.D(x)

        score = out.item()

        return score