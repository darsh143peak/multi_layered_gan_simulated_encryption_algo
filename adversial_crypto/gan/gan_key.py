import torch
import os

from gan.generator import Generator


class GANKey:

    def __init__(self):

        self.G = Generator()
        self.G.eval()


    def generate_noise(self):

        noise = torch.randn(1, 16)

        out = self.G(noise)

        key = out.detach().numpy().tobytes()

        with open("data/gan_noise.bin", "wb") as f:
            f.write(key)

        return key


    def load_noise(self):

        with open("data/gan_noise.bin", "rb") as f:
            return f.read()