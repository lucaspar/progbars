from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from time import sleep
from typing import Any

from loguru import logger as log
from rich.traceback import install
from tqdm.auto import tqdm, trange

install(show_locals=True)


def prog_bar_opts() -> dict[str, Any]:
    return {
        "bar_format": "{l_bar}{bar}| {n_fmt}/{total_fmt} [{elapsed}<{remaining}, {rate_fmt}]",
        "colour": "#22ff88",
        "ncols": 95,
    }


def nested_prog_bars() -> None:
    opts = prog_bar_opts()
    for _i in trange(4, desc="1st loop", **opts):
        for _j in trange(5, desc="2nd loop", leave=False, **opts):
            for _k in trange(50, desc="3rd loop", leave=False, **opts):
                sleep(0.01)


def progresser(n: int) -> None:
    interval = 0.3 / (n / 2 + 2)
    total = 50
    text = f"#{n}, est. {interval * total:<04.2}s"
    for idx in trange(total, desc=text, leave=False, **prog_bar_opts()):
        sleep(interval)
        if n == 4 and idx == total // 2:
            sleep(2)  # simulate a hiccup for one thread
    now = datetime.now().strftime("%H:%M:%S")
    tqdm.write(f"Thread #{n} completed at {now}.")


def threaded_prog_bars() -> None:
    thread_numbers = list(range(9))
    with ThreadPoolExecutor() as p:
        p.map(progresser, thread_numbers)
    sleep(0.5)  # allow last bar to clear
    tqdm.write("All threads completed.")


def main() -> None:
    log.info("Nested progress bars example:")
    nested_prog_bars()

    log.info("Threaded progress bars example:")
    threaded_prog_bars()


if __name__ == "__main__":
    main()
