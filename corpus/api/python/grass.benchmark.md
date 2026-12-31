# grass.benchmark

See the source under the GRASS Python prefix (`etc/python/grass/benchmark/`).

## benchmark_nprocs(module, label, max_nprocs=None, repeat=5, shuffle=True, *, nprocs=None)

Benchmark module using different values of nprocs.

Source: `/usr/local/grass87/etc/python/grass/benchmark/runners.py:209`

## benchmark_resolutions(module, resolutions, label, repeat=5, nprocs=None)

Benchmark module using different resolutions.

Source: `/usr/local/grass87/etc/python/grass/benchmark/runners.py:306`

## benchmark_single(module, label, repeat=5)

Benchmark module as is without changing anything.

Source: `/usr/local/grass87/etc/python/grass/benchmark/runners.py:156`

## join_results(results, prefixes=None, select=None, prefixes_as_labels=False)

Join multiple lists of results together

Source: `/usr/local/grass87/etc/python/grass/benchmark/results.py:71`

## join_results_from_files(source_filenames, prefixes=None, select=None, prefixes_as_labels=False)

Join multiple files into one results object.

Source: `/usr/local/grass87/etc/python/grass/benchmark/results.py:100`

## load_results(data)

Load results structure from JSON.

Source: `/usr/local/grass87/etc/python/grass/benchmark/results.py:53`

## load_results_from_file(filename)

Loads results from a JSON file.

Source: `/usr/local/grass87/etc/python/grass/benchmark/results.py:63`

## machine_info()

Describe the machine and the GRASS build which run the benchmark.

Source: `/usr/local/grass87/etc/python/grass/benchmark/runners.py:77`

## nprocs_overview_plot(results, filename=None, unit='thread', data_label='data size', figsize=(7.2, 3.9), dpi=150)

Plot run time, speedup, and peak memory of nprocs benchmarks side by side.

Source: `/usr/local/grass87/etc/python/grass/benchmark/overview.py:598`

## nprocs_plot(results, filename=None, title=None, metric='time', figsize=None, dpi=None)

Plot results from a multiple nprocs (thread) benchmarks.

Source: `/usr/local/grass87/etc/python/grass/benchmark/plots.py:67`

## num_cells_plot(results, filename=None, title=None, show_resolution=False)

Plot results from a multiple raster grid size benchmarks.

Source: `/usr/local/grass87/etc/python/grass/benchmark/plots.py:144`

## save_results(data)

Save results structure to JSON.

Source: `/usr/local/grass87/etc/python/grass/benchmark/results.py:30`

## save_results_to_file(results, filename)

Saves results to as file as JSON.

Source: `/usr/local/grass87/etc/python/grass/benchmark/results.py:44`

