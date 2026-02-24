
from ST7735 import TFT
import sysfont
from machine import SPI, Pin
import time
import math

spi = SPI(1, baudrate=20000000, polarity=0, phase=0,
          sck=Pin(10), mosi=Pin(11), miso=None)
main_screen = TFT(spi, 16, 17, 18)
main_screen.init_7735(main_screen.REDTAB80x160)

projector_screen = TFT(spi, 16, 20, 19)
projector_screen.init_7735(projector_screen.REDTAB80x160)


def testlines(color, tft):
    tft.fill(TFT.BLACK)
    for x in range(0, tft.size()[0], 6):
        tft.line((0,0),(x, tft.size()[1] - 1), color)
    for y in range(0, tft.size()[1], 6):
        tft.line((0,0),(tft.size()[0] - 1, y), color)

    tft.fill(TFT.BLACK)
    for x in range(0, tft.size()[0], 6):
        tft.line((tft.size()[0] - 1, 0), (x, tft.size()[1] - 1), color)
    for y in range(0, tft.size()[1], 6):
        tft.line((tft.size()[0] - 1, 0), (0, y), color)

    tft.fill(TFT.BLACK)
    for x in range(0, tft.size()[0], 6):
        tft.line((0, tft.size()[1] - 1), (x, 0), color)
    for y in range(0, tft.size()[1], 6):
        tft.line((0, tft.size()[1] - 1), (tft.size()[0] - 1,y), color)

    tft.fill(TFT.BLACK)
    for x in range(0, tft.size()[0], 6):
        tft.line((tft.size()[0] - 1, tft.size()[1] - 1), (x, 0), color)
    for y in range(0, tft.size()[1], 6):
        tft.line((tft.size()[0] - 1, tft.size()[1] - 1), (0, y), color)


def tftprinttest(font, tft):
    tft.fill(TFT.BLACK)
    v = 0
    tft.text((0, v), "Hello World!", TFT.RED, font, 1, nowrap=True)
    v += font["Height"]
    tft.text((0, v), "Hello World!", TFT.YELLOW, font, 2, nowrap=True)
    v += font["Height"] * 2
    tft.text((0, v), "Hello World!", TFT.GREEN, font, 3, nowrap=True)
    v += font["Height"] * 3
    tft.text((0, v), str(1234.567), TFT.BLUE, font, 4, nowrap=True)

def test_main():
    # testlines(main_screen.RED, main_screen)
    tftprinttest(sysfont.sysfont, main_screen)
    # testlines(projector_screen.RED, projector_screen)
    tftprinttest(sysfont.sysfont, projector_screen)
    time.sleep_ms(100)

if __name__ == "__main__":
    test_main()
