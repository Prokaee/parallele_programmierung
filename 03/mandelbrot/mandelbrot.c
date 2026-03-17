#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

// Include that allows to print result as an image
#define STB_IMAGE_WRITE_IMPLEMENTATION
#include "stb_image_write.h"

// Default size of image
#define X 1280
#define Y 720
#define MAX_ITER 10000

void calc_mandelbrot(uint8_t image[Y][X]) {
	// Precompute scale factors to map pixel coords to complex plane
	// x: [0, X) -> [-2.5, 1.0)   y: [0, Y) -> [-1.0, 1.0)
	double x_scale = 3.5 / X;
	double y_scale = 2.0 / Y;

	// Only iterate top half — Mandelbrot is symmetric about the real axis (y=0)
	for (int py = 0; py < Y / 2; py++) {
		double cy = py * y_scale - 1.0; // imaginary part of c

		for (int px = 0; px < X; px++) {
			double cx = px * x_scale - 2.5; // real part of c

			// z = x + yi, starting at z = 0
			double x = 0.0, y = 0.0;
			double x2 = 0.0, y2 = 0.0; // precomputed x² and y² to avoid redundant mults
			int iteration = 0;

			// Iterate z = z² + c until |z| > 2 (escaped) or max iterations reached
			while (x2 + y2 <= 4.0 && iteration < MAX_ITER) {
				y = 2.0 * x * y + cy;   // imag part of z² + c: 2xy + cy
				x = x2 - y2 + cx;       // real part of z² + c: x² - y² + cx
				x2 = x * x;
				y2 = y * y;
				iteration++;
			}

			// Map iteration count to grayscale [0, 255]
			uint8_t val = (uint8_t)((iteration * 255) / MAX_ITER);
			image[py][px] = val;           // top half
			image[Y - 1 - py][px] = val;  // mirror to bottom half
		}
	}
}

int main() {
	uint8_t image[Y][X];

	calc_mandelbrot(image);

	const int channel_nr = 1, stride_bytes = 0;
	stbi_write_png("mandelbrot.png", X, Y, channel_nr, image, stride_bytes);
	return EXIT_SUCCESS;
}