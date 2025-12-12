import sys
import asyncio
from src.agent import run_interactive, run_oneshot

def main():
    if len(sys.argv) > 1:
        query = " ".join(sys.argv[1:])
        asyncio.run(run_oneshot(query))
    else:
        asyncio.run(run_interactive())

if __name__ == "__main__":
    main()
