# Coding model strategy (for OpenCode)

Data from the Hugging Face and OpenRouter public APIs, 2026-12-27. Prices are USD per million tokens (input / output)
and change often. **No real model request has been made yet: no API key was available.**

## Requested candidates
| | Qwen3-Coder-Next | Qwen3-Coder-30B-A3B-Instruct | DeepSeek-Coder-V2-Lite-Instruct |
|---|---|---|---|
| Licence | Apache-2.0 | Apache-2.0 | DeepSeek model licence |
| Parameters (HF) | 79.7 B (MoE) | 30.5 B (MoE) | 15.7 B |
| OpenRouter | yes, 256K ctx, $0.11–0.12 / $0.80 | yes, 256K ctx, $0.07–0.15 / $0.28–0.60 | **not listed** |
| Providers seen | Chutes (fp4), Parasail (bf16) | SiliconFlow (fp8), Amazon Bedrock | none found on HF |
| Tools / structured output | yes / yes | yes / yes | unverified |
| Colab feasibility (estimate) | needs ~50 GB at 4-bit; not practical | ~20 GB at 4-bit; needs L4/A100 class | ~10 GB at 4-bit; fits a T4 |

## Decision
| Slot | Gateway combo | Upstream |
|---|---|---|
| Primary | `orkestr-code` | `qwen/qwen3-coder-next`, then the two below on failure |
| Secondary | `orkestr-secondary` | `qwen/qwen3-coder-30b-a3b-instruct` |
| Fallback | `orkestr-fallback` | `deepseek/deepseek-v4.1-flash` (1M ctx, $0.05 / $0.24) |

DeepSeek-Coder-V2-Lite was replaced because no hosted provider serves it, so it cannot act as an automatic fallback.

## Worth comparing
The catalogue has moved since these candidates were chosen. `qwen/qwen3.8-flash`, `z-ai/glm-5.3` and
`deepseek/deepseek-v4.1-flash` advertise 1M context, tools and structured output at similar or lower input prices.
After a week on Qwen3-Coder-Next, repeat two real tasks on one of them and compare. Change the list in
`scripts/setup-gateway.py` if it wins.

## Colab and Google One
Google AI Pro includes about 200 Colab compute units a month, rolling out by region; AI Plus 50. Other Google One
plans do not imply compute. Check your plan and the units shown in Colab. Use Colab for experiments, not as a coding
model server: sessions end and it is not a production endpoint.

## Acceptance test once a key exists
1. `./scripts/gateway.sh cli chat --model orkestr-code "reply OK"`
2. In OpenCode: read a file, edit it, run `pnpm test` (proves real tool calling).
3. Repeat with `orkestr-secondary` and `orkestr-fallback`.
4. Record provider, latency and cost. If a provider mishandles tool calls, pin or exclude it in OpenRouter settings.
