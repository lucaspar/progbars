import asyncio
import platform
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from time import sleep
from typing import Any

import requests
from loguru import logger as log
from rich.traceback import install
from tqdm.asyncio import tarange
from tqdm.asyncio import tqdm as tqdm_async
from tqdm.auto import tqdm, trange

install(show_locals=True)


def setup_loguru() -> None:
    _ = log.configure(
        handlers=[
            dict(  # pyright: ignore[reportArgumentType]
                sink=lambda msg: tqdm.write(msg, end=""),  # pyright: ignore[reportUnknownArgumentType, reportUnknownLambdaType]
                colorize=True,
            )
        ]
    )


def prog_bar_opts() -> dict[str, Any]:
    return {
        # explicitly setting ascii on Windows to avoid issues with unicode characters:
        # https://github.com/tqdm/tqdm/issues/454#issuecomment-335416815
        "ascii": platform.system() == "Windows",
        "bar_format": "{desc}: {percentage:3.0f}% {bar} {n_fmt}/{total_fmt} [{elapsed}<{remaining}, {rate_fmt}]",
        "colour": "#22ff88",
        "ncols": 95,
    }


def nested_prog_bars() -> None:
    opts = prog_bar_opts()
    for _i in trange(3, desc="1st loop", **opts):
        for _j in trange(4, desc="2nd loop", leave=False, **opts):
            for _k in trange(50, desc="3rd loop", leave=False, **opts):
                sleep(0.01)


def progresser(n: int) -> None:
    interval = 0.3 / (n / 2 + 2)
    total = 50
    text = f"Thread #{n}"
    prog = trange(total, desc=text, leave=False, **prog_bar_opts())
    for idx in prog:
        sleep(interval)
        if n == 4 and idx == total // 2:
            sleep(2)  # simulate a hiccup for one thread
    now = datetime.now().strftime("%H:%M:%S")
    log.info(f"Thread #{n} completed at {now}.")


def threaded_prog_bars() -> None:
    thread_numbers = list(range(9))
    with ThreadPoolExecutor() as p:
        p.map(progresser, thread_numbers)
    sleep(0.5)  # allow last bar to clear
    log.info("All threads completed.")


async def async_progresser(n: int) -> None:
    interval = 0.3 / (n / 2 + 2)
    total = 50
    text = f"Async Task #{n}"
    INCREASING_TASK_ID = 0
    if n != INCREASING_TASK_ID:
        with tarange(total, desc=text, leave=False, **prog_bar_opts()) as prog:
            async for idx in prog:
                await asyncio.sleep(interval)
                if n == 4 and idx == total // 2:
                    # according to tqdm's docs, break is not caught by async iterators,
                    # so we need to use the context manager above for a proper cleanup.
                    break
    else:
        # simulate a dynamic total change for task INCREASING_TASK_ID
        with tqdm_async(total=total, desc=text, leave=False, **prog_bar_opts()) as prog:
            while True:
                await asyncio.sleep(interval)
                prog.update(1)
                if prog.n >= prog.total:
                    break
                # increase total dynamically every 10 steps
                if prog.n % 10 == 0:
                    prog.total += 4
                    prog.refresh()
    now = datetime.now().strftime("%H:%M:%S")
    steps = prog.n if "prog" in locals() else 0
    log.info(f"Async Task #{n} completed at {now} after {steps} steps.")


async def main_async() -> None:
    task_numbers = list(range(5))
    await asyncio.gather(*(async_progresser(n) for n in task_numbers))
    await asyncio.sleep(0.5)  # allow last bar to clear
    log.info("All async tasks completed.")


def asyncio_prog_bars() -> None:
    asyncio.run(main_async())


def progress_bar_with_requests() -> None:
    # url = "https://ash-speed.hetzner.com/100MB.bin"
    url = "http://ipv4.download.thinkbroadband.com/10MB.zip"
    response = requests.head(url)
    total_size = int(response.headers.get("content-length", 0))
    block_size = 1024

    opts = prog_bar_opts()
    opts.update({"unit": "iB", "unit_scale": True, "unit_divisor": 1024})

    with (
        requests.get(url, stream=True) as req,
        tqdm(total=total_size, desc="Downloading", **opts) as prog,
    ):
        for data in req.iter_content(block_size):
            prog.update(len(data))
    log.info("Download completed.")


def main() -> None:
    setup_loguru()

    log.info("Nested progress bars example:")
    nested_prog_bars()

    log.info("Threaded progress bars example:")
    threaded_prog_bars()

    log.info("AsyncIO progress bars example with dynamic total:")
    asyncio_prog_bars()

    log.info("Progress bar with requests example")
    progress_bar_with_requests()


if __name__ == "__main__":
    main()
