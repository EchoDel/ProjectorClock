# Projector Clock

Project to create a clock which both is a projector and has two backlight colours based on the time to let a toddler know when its time to get up.

## How to run this

To get micropython extension to work in linux pycharm needs to be run as admin.

https://www.iditect.com/program-example/linux--running-pycharm-as-root-from-launcher.html

# Resources Used



## GPS module

https://randomnerdtutorials.com/raspberry-pi-pico-neo-6m-micropython/
https://www.youtube.com/watch?v=0nM08xuiuhA

## ST7735 Driver

Taken from https://github.com/AntonHermann/st7735-pico-micropython

## Wiring

Projector LCD
import g
SPI
* SCL 10
* SDA 11


Screens

* DC 16
* CS1 18
* Res1 17
* CS2 19
* Res2 20
* BLk 13

