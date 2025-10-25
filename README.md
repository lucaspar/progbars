# Progress Bars Demo

A showcase of different progress bar implementations using [`tqdm`](https://github.com/tqdm/tqdm), [`rich`](https://rich.readthedocs.io/), and [`loguru`](https://loguru.readthedocs.io/).

[![asciicast](https://asciinema.org/a/gvp8uJIf5u5TJRNe6gT2fDUOC.svg?cache=1)](https://asciinema.org/a/gvp8uJIf5u5TJRNe6gT2fDUOC)

## Examples

+ **Nested progress bars** — demonstrates multiple nested loops with progress tracking
+ **Threaded progress bars** — shows progress bars for concurrent tasks using `ThreadPoolExecutor`
+ **Async progress bars** — displays progress for asynchronous tasks with dynamic total updates
+ **HTTP download progress** — tracks download progress for remote files (commented out by default)

## Running

```bash
uv run main.py
```
