# Progress Bars Demo

A showcase of different progress bar implementations using [`tqdm`](https://github.com/tqdm/tqdm).

[![asciicast](https://asciinema.org/a/gvp8uJIf5u5TJRNe6gT2fDUOC.svg?cache=1)](https://asciinema.org/a/gvp8uJIf5u5TJRNe6gT2fDUOC)

## Examples

+ **Nested** — simple demonstration of multiple nested loops with progress tracking
+ **Threaded** — shows progress bars for concurrent tasks using `ThreadPoolExecutor`
+ **AsyncIO** — displays progress for asynchronous tasks with a total that increases over time
+ **HTTP download progress** — tracks download progress for remote files

## Running

```bash
uv run main.py
```
