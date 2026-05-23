import csv
import argparse
import math
import statistics
from unittest import result

import numpy as np
import time


class Benchmark:
    def __init__(self, name, func):
        self.name = name
        self.func = func
        self.value = None
        self.time_ms = None

    def run(self, data):
        start = time.perf_counter() * 1000
        self.value = self.func(data)

        end = time.perf_counter() * 1000
        self.time_ms = end - start
        return self.value, self.time_ms

    def report(self):
        return f"{self.name:<25} {self.value:<16.1f} {self.time_ms:.2f}"


parser = argparse.ArgumentParser()
parser.add_argument('--input')
parser.add_argument('--method')
args = parser.parse_args()

print(f"Input file: {args.input}")
print(f"Method: {args.method}")


def sum_loop(nums):
    sum_nums = 0

    for num in nums:
        sum_nums += num
    return sum_nums


def sum_builtin(nums):
    sum_nums = sum(nums)
    return sum_nums


def sum_np(nums):
    sum_nums = np.sum(nums)
    return sum_nums


def mean_basic(nums):
    return sum_builtin(nums) / len(nums)


def mean_np(nums):
    return np.mean(nums)


def mean_stats(nums):
    return statistics.mean(nums)


def compute_median(nums):
    nums.sort()
    n = len(nums)
    mid = n // 2
    if n % 2 == 0:
        return (nums[mid - 1] + nums[mid]) / 2
    return nums[mid]


def compute_variance(nums):
    mean = mean_basic(nums)
    n = len(nums)

    return sum((x - mean) ** 2 for x in nums) / n


def compute_std_dev_basic(nums):
    # return math.sqrt(compute_variance(nums))
    return compute_variance(nums) ** 0.5


def median_np(nums):
    return np.median(nums)


def median_stats(nums):
    return statistics.median(nums)


def compute_std_dev_stats(nums):
    return statistics.stdev(nums)


def compute_std_dev_np(nums):
    return np.std(nums)


numbers = []
with open(args.input, mode='r') as file:
    reader = csv.reader(file)
    next(reader)
    for row in reader:
        numbers.append(float(row[0]))

# numbers = np.array(numbers)
total_count = len(numbers)
print(f"total count: {total_count}")

if args.method == 'all':
    benchmarks = [
        Benchmark("sum_loop", sum_loop),
        Benchmark("sum_builtin", sum_builtin),
        Benchmark("sum_np", sum_np),
        Benchmark("mean_basic", mean_basic),
        Benchmark("mean_basic", mean_basic),
        Benchmark("mean_np", mean_np),
        Benchmark("mean_stats", mean_stats),
        Benchmark("compute_median", compute_median),
        Benchmark("median_stats", median_stats),
        Benchmark("median_np", median_np),
        Benchmark("compute_variance", compute_variance),
        Benchmark("compute_std-dev_np", compute_std_dev_np),
        Benchmark("compute_std_dev_basic", compute_std_dev_basic),
        Benchmark("compute_std_dev_stats", compute_std_dev_stats),
    ]

if args.method == 'sum':
    benchmarks = [
        Benchmark("sum_loop", sum_loop),
        Benchmark("sum_builtin", sum_builtin),
        Benchmark("sum_np", sum_np),
    ]

if args.method == 'mean':
    benchmarks = [
        Benchmark("mean_basic", mean_basic),
        Benchmark("mean_np", mean_np),
        Benchmark("mean_stats", mean_stats),
    ]

if args.method in ('std-dev' or 'var'):
    benchmarks = [
        Benchmark("compute_std-dev_np", compute_std_dev_np),
        Benchmark("compute_std_dev_basic", compute_std_dev_basic),
        Benchmark("compute_std_dev_stats", compute_std_dev_stats),
    ]

if args.method == 'median':
    benchmarks = [
        Benchmark("compute_median", compute_median),
        Benchmark("median_stats", median_stats),
        Benchmark("median_np", median_np),
    ]

for benchmark in benchmarks:
    benchmark.run(numbers)

print("Method                    Result           Time (ms)")
print("------                    ------           ---------")

for benchmark in benchmarks:
    print(benchmark.report())
