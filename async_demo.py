import asyncio
import time

async def fake_llm_call(prompt:str,delay: float) -> str:
    print(f"Sending prompt :'{prompt}' (takes {delay}s)")
    await asyncio.sleep(delay)
    print(f"<- Received response for: '{prompt}'")
    return f"Response to: {prompt}"

async def run_sequential()->None:
    print("--- SEQUENTIAL ---")
    start = time.perf_counter()

    
    await fake_llm_call("Summarize README", 1.5)
    await fake_llm_call("Generate unit tests", 2.0)
    await fake_llm_call("Check SQL schema", 1.0)

    elapsed = time.perf_counter() - start
    print(f"Sequential total time: {elapsed:.2f}s\n")

async def run_concurrent()->None:
    print("--- CONCURRENT (asyncio.gather) ---")

    start = time.perf_counter()

    results = await asyncio.gather(
        fake_llm_call("Summarize README", 1.5),
        fake_llm_call("Generate unit tests", 2.0),
        fake_llm_call("Check SQL schema", 1.0),
    )

    elapsed = time.perf_counter() - start
    print(f"Concurrent total time: {elapsed:.2f}s")
    print(f"Results count: {len(results)}")

    

async def main() -> None:
    await run_sequential()
    await run_concurrent()


if __name__ == "__main__":
    asyncio.run(main())