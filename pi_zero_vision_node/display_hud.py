import numpy as np
import board
import displayio
import fourwire
from adafruit_ili9341 import ILI9341


class DisplayHUD:
    def __init__(self):
        displayio.release_displays()
        spi = board.SPI()
        tft_dc, tft_reset, tft_cs = board.D24, board.D25, board.D8
        bus = fourwire.FourWire(spi, command=tft_dc, chip_select=tft_cs, reset=tft_reset)
        self.display = ILI9341(bus, width=320, height=240, rotation=90)

    def push_frame(self, pil_img):
        img_array = np.array(pil_img.convert("RGB"), dtype=np.uint16)
        r = (img_array[:, :, 0] >> 3) << 11
        g = (img_array[:, :, 1] >> 2) << 5
        b = (img_array[:, :, 2] >> 3)
        rgb565_bytes = (r | g | b).byteswap().tobytes()

        self.display.bus.send(42, b'\x00\x00\x01\x3f') 
        self.display.bus.send(43, b'\x00\x00\x00\xef') 
        self.display.bus.send(44, rgb565_bytes)