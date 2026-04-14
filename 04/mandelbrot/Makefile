CFLAGS = -std=gnu11 -Wall -Wextra -O3 -march=westmere -ffast-math -lpthread -lm

.PHONY: all
all: mandelbrot

.PHONY: clean
clean:
	$(RM) mandelbrot mandelbrot.png

mandelbrot: mandelbrot.c
