import asyncio
import time
import statistics
import httpx

BASE_URL = "http://localhost:8000"


async def request_task(client, task_id):
    start = time.perf_counter()

    response = await client.get(
        f"/api/tasks/{task_id}"
    )

    duration = time.perf_counter() - start

    response.raise_for_status()

    return duration


async def main():
    task_id = "task-001"

    async with httpx.AsyncClient(
        base_url=BASE_URL,
        timeout=10.0,
    ) as client:
        tasks = [
            request_task(client, task_id)
            for _ in range(50)
        ]

        results = await asyncio.gather(*tasks)

    results.sort()

    print("请求数量:", len(results))
    print("平均耗时:", statistics.mean(results))
    print("最大耗时:", max(results))
    print("最小耗时:", min(results))
    print("P50:", results[24])
    print("P95:", results[46])
    print("P99:", results[49])

if __name__ == "__main__":
    asyncio.run(main())
