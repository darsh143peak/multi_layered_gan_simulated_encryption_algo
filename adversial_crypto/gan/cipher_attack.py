import torch

from gan.discriminator import Discriminator


class CipherAttack:

    def __init__(self):

        self.D = Discriminator()
        self.D.eval()


    def check_cipher(self, text):

        data = text.encode()

        nums = list(data[:16])

        if len(nums) < 16:
            nums += [0] * (16 - len(nums))

        x = torch.tensor(nums, dtype=torch.float32).unsqueeze(0)

        out = self.D(x)

        score = out.item()

        return score