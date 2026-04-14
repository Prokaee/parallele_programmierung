#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

// Version 1: column-major traversal (j outer, i inner)
// Bad for cache — jumps by n elements each inner iteration

int main(int argc, char* argv[]) {
	if (argc != 2) {
		fprintf(stderr, "Usage: %s <matrix_size>\n", argv[0]);
		return EXIT_FAILURE;
	}
	size_t n = atol(argv[1]);

	int32_t* a = malloc(n * n * sizeof(int32_t));
	int32_t* b = malloc(n * n * sizeof(int32_t));
	int32_t* c = malloc(n * n * sizeof(int32_t));

	// Initialize with some values
	for (size_t i = 0; i < n * n; i++) {
		a[i] = i % 100;
		b[i] = (i + 1) % 100;
	}

	struct timespec start, end;
	clock_gettime(CLOCK_MONOTONIC, &start);

	// Column-major: outer j, inner i
	for (size_t j = 0; j < n; ++j) {
		for (size_t i = 0; i < n; ++i) {
			c[i * n + j] = a[i * n + j] * b[i * n + j];
		}
	}

	clock_gettime(CLOCK_MONOTONIC, &end);
	double elapsed = (end.tv_sec - start.tv_sec) + (end.tv_nsec - start.tv_nsec) / 1e9;
	printf("V1 (col-major): n=%zu, Time: %.4f seconds\n", n, elapsed);

	free(a);
	free(b);
	free(c);
	return EXIT_SUCCESS;
}
