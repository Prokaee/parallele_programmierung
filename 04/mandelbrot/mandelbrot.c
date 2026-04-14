#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <pthread.h>
#include <time.h>

#define STB_IMAGE_WRITE_IMPLEMENTATION
#include "stb_image_write.h"

#define X 1280
#define Y 720
#define MAX_ITER 10000

typedef struct {
	int start_row;
	int end_row;
	uint8_t (*image)[X];
} thread_args_t;

void* thread_func(void* arg) {
	thread_args_t* args = (thread_args_t*)arg;

	double x_scale = 3.5 / X;
	double y_scale = 2.0 / Y;

	for (int py = args->start_row; py < args->end_row; py++) {
		double cy = py * y_scale - 1.0;

		for (int px = 0; px < X; px++) {
			double cx = px * x_scale - 2.5;
			double x = 0.0, y = 0.0, x2 = 0.0, y2 = 0.0;
			int iteration = 0;

			while (x2 + y2 <= 4.0 && iteration < MAX_ITER) {
				y = 2.0 * x * y + cy;
				x = x2 - y2 + cx;
				x2 = x * x;
				y2 = y * y;
				iteration++;
			}

			uint8_t val = (uint8_t)((iteration * 255) / MAX_ITER);
			args->image[py][px] = val;
			args->image[Y - 1 - py][px] = val;
		}
	}

	return NULL;
}

int main(int argc, char* argv[]) {
	if (argc != 2) {
		fprintf(stderr, "Usage: %s <num_threads>\n", argv[0]);
		return EXIT_FAILURE;
	}
	int num_threads = atoi(argv[1]);

	uint8_t image[Y][X];

	struct timespec start, end;
	clock_gettime(CLOCK_MONOTONIC, &start);

	pthread_t pthreadarray[num_threads];
	thread_args_t argsarray[num_threads];

	int half = Y / 2;

	for (int i = 0; i < num_threads; i++) {
		argsarray[i].start_row = i * half / num_threads;
		argsarray[i].end_row = (i + 1) * half / num_threads;
		argsarray[i].image = image;
		pthread_create(&pthreadarray[i], NULL, thread_func, &argsarray[i]);
	}

	for (int i = 0; i < num_threads; i++) {
		pthread_join(pthreadarray[i], NULL);
	}

	clock_gettime(CLOCK_MONOTONIC, &end);
	double elapsed = (end.tv_sec - start.tv_sec) + (end.tv_nsec - start.tv_nsec) / 1e9;
	printf("Threads: %d, Time: %.4f seconds\n", num_threads, elapsed);

	const int channel_nr = 1, stride_bytes = 0;
	stbi_write_png("mandelbrot.png", X, Y, channel_nr, image, stride_bytes);
	return EXIT_SUCCESS;
}
