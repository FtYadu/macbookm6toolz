# Apple silicon with 32 GB • working alongside an editor

Treat the target as a starting profile. Run `python3 hub.py doctor` to see the host architecture, chip and memory on macOS. An x86_64 process on an Apple silicon machine may be running through translation. Check the interpreter before diagnosing model speed.

| Session | Starting point | What to watch |
| --- | --- | --- |
| Editing or colour | Leave inference idle during exports. Use proxies when needed. | Dropped frames and export time |
| Drafting | Try one locally available quantised 3–8B model, one request at a time, with 4096 tokens of context. | Memory pressure, swap trend and accuracy |
| Development | Start only the services the task needs. | Disk growth and idle CPU |
| Large batch | Benchmark one representative item before queueing the rest. | Elapsed time, scratch space and failures |

These are conservative trials, not benchmarks. CPU and GPU workloads share the memory budget. Model weights, context, image inputs and other apps all matter. Compare Activity Monitor before and during the same test. Reduce context or concurrency if pressure stays elevated. Do not clear caches or kill processes automatically.

## Ollama draft check

Use an installed local model from `ollama list`. Check the server's model and network configuration before using sensitive text. A loopback endpoint alone cannot establish what a server does downstream. See [Ollama generation](https://docs.ollama.com/api/generate).

```sh
printf '%s' 'Give three short hooks for a fictional coffee shoot.' | python3 hub.py run draft MODEL
```

Replace MODEL with a local model name. The adapter uses 127.0.0.1 port 11434, requests a 512-token output limit and immediate unload, and accepts up to 6000 characters. Character count does not guarantee token fit. Shorten the prompt if output misses details. No model is bundled.
